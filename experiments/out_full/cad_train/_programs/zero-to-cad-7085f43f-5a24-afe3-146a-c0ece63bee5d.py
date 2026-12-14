import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
SPLINE_CONTROL_OFFSET = 20.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
BOSS_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 5.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 10.0
CLEARANCE = 8.0
plate = s3d.extrude("EndPlate", s3d.poly([(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2), s3d.arc(center=(-PLATE_LENGTH / 2, 0), r=SPLINE_CONTROL_OFFSET, start=90, end=270)]), PLATE_THICKNESS)
boss_x = PLATE_LENGTH / 2 - RIB_OFFSET
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=boss_x, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, BOSS_HOLE_DIA, depth=PLATE_THICKNESS + BOSS_HEIGHT, on=(boss_x, 0))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CLEARANCE, PLATE_WIDTH - 2 * CLEARANCE).move(x=0, y=0))
recess = s3d.extrude("RibRecessTool", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_OFFSET), RIB_THICKNESS)
s3d.cut(plate, s3d.at(s3d.copy(recess), x=RIB_OFFSET - PLATE_LENGTH / 2, z=0), s3d.at(recess, x=PLATE_LENGTH / 2 - RIB_OFFSET, z=0))