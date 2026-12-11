// SPDX-License-Identifier: GPL-3.0-only
/*
 * C47's 400x240 one-bit screen -> the CG50's 396x224 RGB565 screen.
 *
 * C47 is patched to lay out for 396x224 (patches/0001-layout-396x224.patch: SCREEN_WIDTH 396,
 * SCREEN_HEIGHT 224, stack lines 32 px instead of 36) while its lcd buffer stays DMCP's
 * 400x240, so this is a 1:1 copy of the buffer's x 0..395, rows 0..223; columns 396..399 and
 * rows 224..239 are never drawn on.
 *
 * Shared by the calculator and the PC test build (plat_present shows the frame).
 */
#include <stdint.h>
#include <string.h>
#include "plat.h"
#include "view.h"

#define SRC_H VIEW_H        // rows 0..223 of the 240; the rest are never drawn on

static int8_t changed[SRC_H];
static int anyChanged = 0;

uint16_t view_paper = 0xE73B;       // light grey-green, #E0E4D8
uint16_t view_ink   = 0x1082;       // near black, #101010

// quad[n]: the 4 pixels of the 4 bits of n (bit 3 first), as two 32-bit words in memory order
// (built from uint16_t pixels, so it is the same on the big-endian CG50 and a little-endian PC).
// A source byte is two lookups and four word stores instead of 8 bit tests and 8 halfword stores.
typedef uint32_t __attribute__((may_alias)) word_t;
static uint32_t quad[16][2];
static uint16_t quadPaper, quadInk;
static int quadMade = 0;

static void makeQuad(uint16_t paper, uint16_t ink) {
  for(int n = 0; n < 16; n++) {
    uint16_t px[4];
    for(int i = 0; i < 4; i++) {
      px[i] = (n >> (3 - i) & 1) ? paper : ink;
    }
    memcpy(quad[n], px, sizeof(px));
  }
  quadPaper = paper;
  quadInk = ink;
  quadMade = 1;
}


void view_init(void) {
  memset(changed, 1, sizeof(changed));
  anyChanged = 1;
}


void plat_row_changed(int row) {
  if(row >= 0 && row < SRC_H) {
    changed[row] = 1;
    anyChanged = 1;
  }
}


void view_all_changed(void) {
  memset(changed, 1, sizeof(changed));
  anyChanged = 1;
}


void plat_flush(void) {
  if(!anyChanged) {
    return;
  }
  uint16_t *fb = plat_framebuffer();
  if(!quadMade || quadPaper != view_paper || quadInk != view_ink) {
    makeQuad(view_paper, view_ink);
  }
  int top = VIEW_H, bottom = -1;
  for(int r = 0; r < SRC_H; r++) {
    if(!changed[r]) {
      continue;
    }
    changed[r] = 0;
    if(r < top) {
      top = r;
    }
    if(r > bottom) {
      bottom = r;
    }
    const uint8_t *line = dmcp_shown_line(r);
    // x = 0..395; pixel x is bit (399-x)&7 of byte (399-x)>>3, 0 = black: byte 49 holds
    // x = 0..7 (bit 7 first), ..., byte 1 x = 384..391, the high half of byte 0 x = 392..395.
    // A row is 792 bytes and the frame 4-byte aligned, so every row starts on a word.
    word_t *out = (word_t *)(fb + r * VIEW_W);
    for(int j = 49; j >= 1; j--) {
      const uint32_t *hi = quad[line[j] >> 4], *lo = quad[line[j] & 15];
      out[0] = hi[0];
      out[1] = hi[1];
      out[2] = lo[0];
      out[3] = lo[1];
      out += 4;
    }
    const uint32_t *last = quad[line[0] >> 4];
    out[0] = last[0];
    out[1] = last[1];
  }
  anyChanged = 0;
  if(bottom >= top) {
    plat_present(top, bottom - top + 1);
  }
}
