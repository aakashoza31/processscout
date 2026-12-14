import sand3d as s3d

ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 5.0
USB_CUT_WIDTH = 12.0
USB_CUT_HEIGHT = 6.0
MOUNTING_HOLE_DIAMETER = 2.0
MOUNTING_HOLE_OFFSET = 5.0
RIB_THICKNESS = 1.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 10.0
EDGE_CHAMFER = 0.5

body = s3d.box("Enclosure", ENCLOSURE_LENGTH, ENCLOSURE_WIDTH, ENCLOSURE_HEIGHT)
inner = s3d.at(s3d.box("Interior cutter", ENCLOSURE_LENGTH - 2 * WALL_THICKNESS, ENCLOSURE_WIDTH - 2 * WALL_THICKNESS, ENCLOSURE_HEIGHT - WALL_THICKNESS), z=0)
s3d.cut(body, inner)
usb = s3d.at(s3d.box("USB cutter", USB_CUT_WIDTH, USB_CUT_HEIGHT, WALL_THICKNESS * 2), z=ENCLOSURE_HEIGHT - WALL_THICKNESS)
s3d.cut(body, usb)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ENCLOSURE_HEIGHT)
s3d.join(body, boss)
slot_depth = RIB_WIDTH + WALL_THICKNESS
slot_z = ENCLOSURE_HEIGHT - RIB_HEIGHT / 2
slots = s3d.at(s3d.box("Rib slot", RIB_THICKNESS, slot_depth, RIB_HEIGHT), on=[s3d.Frame((0, -ENCLOSURE_WIDTH / 2 + slot_depth / 2, slot_z)), s3d.Frame((0, ENCLOSURE_WIDTH / 2 - slot_depth / 2, slot_z))])
s3d.cut(body, slots)
s3d.chamfer(body, EDGE_CHAMFER, edges="side")