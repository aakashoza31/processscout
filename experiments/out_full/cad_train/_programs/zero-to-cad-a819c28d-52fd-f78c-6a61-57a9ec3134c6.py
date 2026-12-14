import sand3d as s3d

FLANGE_WIDTH = 80
FLANGE_LENGTH = 100
FLANGE_THICKNESS = 10
MOUNT_HOLE_DIA = 8
MOUNT_HOLE_SPACING = 60
BOSS_DIA = 30
BOSS_HEIGHT = 20
DHOLE_RADIUS = 12
DHOLE_FLAT_WIDTH = 15
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
RIB_WIDTH = 10
RIB_HEIGHT = 5
CUTTER_EXTRA_DEPTH = 0.1

plate = s3d.extrude("Flange", s3d.rect(FLANGE_WIDTH, FLANGE_LENGTH), FLANGE_THICKNESS)
corners = s3d.at(s3d.extrude("Corner extension", s3d.rect(RIB_WIDTH, RIB_WIDTH), FLANGE_THICKNESS), on=s3d.grid(2, 2, FLANGE_WIDTH, FLANGE_LENGTH))
s3d.join(plate, corners)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
boss = s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT)
d_cut = s3d.cylinder("D hole cutter", 2 * DHOLE_RADIUS, BOSS_HEIGHT + CUTTER_EXTRA_DEPTH)
flat = s3d.at(s3d.box("Flat trim", DHOLE_FLAT_WIDTH, 2 * DHOLE_RADIUS, BOSS_HEIGHT + CUTTER_EXTRA_DEPTH), x=-DHOLE_RADIUS + DHOLE_FLAT_WIDTH / 2)
s3d.cut(d_cut, flat)
s3d.cut(boss, d_cut)
s3d.join(plate, boss)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")