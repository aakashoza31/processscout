import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
TOP_LENGTH = 60.0
TOP_WIDTH = 30.0
BOOT_HEIGHT = 70.0
SECTION_HEIGHT = 7.0
TUBE_INNER_RADIUS = 6.0
LATCH_THICK = 5.0
LATCH_HEIGHT = 20.0
LATCH_WIDTH = 15.0
LATCH_START = 20.0
CHAMFER_SIZE = 1.0
HOLE_DIA = 2.0
HOLE_SPACING = 30.0

boot = s3d.loft("Boot", s3d.rect(BASE_LENGTH, BASE_WIDTH), s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=BOOT_HEIGHT))
inner = s3d.cylinder("inner", 2 * TUBE_INNER_RADIUS, BOOT_HEIGHT + 2)
boot = s3d.cut(boot, s3d.at(inner, z=-(BOOT_HEIGHT + 2) / 2))
latch_x = BASE_LENGTH / 2 - LATCH_THICK / 2 - 0.5
latch = s3d.box("Latch", LATCH_THICK, LATCH_HEIGHT, LATCH_WIDTH)
boot = s3d.join(boot, s3d.at(latch, x=latch_x, z=LATCH_START))
taper = (BASE_LENGTH - TOP_LENGTH) / (2 * BOOT_HEIGHT)
side_x = BASE_LENGTH / 2 - taper * BOOT_HEIGHT / 2
side = s3d.Frame((side_x, 0, BOOT_HEIGHT / 2), normal=(1, 0, taper), up=(0, 1, 0))
s3d.hole(boot, HOLE_DIA, depth=BASE_LENGTH + BOOT_HEIGHT, on=s3d.grid(1, 2, 0, HOLE_SPACING, on=side))
s3d.chamfer(boot, CHAMFER_SIZE, angle=45)
