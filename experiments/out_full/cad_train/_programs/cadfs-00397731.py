import sand3d as s3d

WIDTH = 311.15
HEIGHT = 295.275
MARGIN = 6.35
STRIP_DEPTH = MARGIN
MAIN_DEPTH = 12.7
MAIN_WIDTH = WIDTH - 2 * MARGIN
MAIN_HEIGHT = HEIGHT - MARGIN
SLOT_WIDTH = 50.8

main = s3d.box("panel", MAIN_WIDTH, MAIN_HEIGHT, MAIN_DEPTH)
main = s3d.at(main, y=-STRIP_DEPTH / 2)
slot = s3d.box("slot cutter", SLOT_WIDTH, MARGIN, MAIN_DEPTH + 2)
slot = s3d.at(slot, y=-MAIN_HEIGHT / 2 + MARGIN / 2 - STRIP_DEPTH / 2, z=-1)
main = s3d.cut(main, slot)
strip = s3d.box("edge strip", WIDTH, STRIP_DEPTH, STRIP_DEPTH)
strip = s3d.at(strip, y=MAIN_HEIGHT / 2, z=MAIN_DEPTH - STRIP_DEPTH)