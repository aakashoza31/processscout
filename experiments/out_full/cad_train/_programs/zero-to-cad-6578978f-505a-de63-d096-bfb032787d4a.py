import sand3d as s3d

RETAINER_LENGTH = 80.0
RETAINER_WIDTH = 30.0
RETAINER_THICKNESS = 4.0
END_RADIUS = 10.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET_ALONG = 20.0
RIB_HEIGHT = 1.5
RIB_THICKNESS = 2.0
RIB_SPACING = 5.0

keyway_length = RETAINER_LENGTH - 2 * END_RADIUS
plate = s3d.extrude("Retainer", s3d.rect(RETAINER_LENGTH, RETAINER_WIDTH, r=END_RADIUS), RETAINER_THICKNESS)
s3d.cut(plate, s3d.at(s3d.box("keyway cutter", keyway_length, KEYWAY_WIDTH, RETAINER_THICKNESS * 1.5), z=-RETAINER_THICKNESS / 4))
ribs = s3d.at(s3d.box("rib", keyway_length, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING).move(y=-RIB_SPACING / 2), z=RETAINER_THICKNESS - RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=10)
s3d.pocket(plate, s3d.rect(keyway_length, KEYWAY_WIDTH + 2), depth=RETAINER_THICKNESS / 2, on=plate.face("top"))