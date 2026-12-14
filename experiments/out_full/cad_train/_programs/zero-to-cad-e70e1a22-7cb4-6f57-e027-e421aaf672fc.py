import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
RIB_SPACING = 12.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 20.0

plate = s3d.extrude("plate", s3d.poly([(-38.0, -30.0), (38.0, -30.0), (40.0, -28.0), (40.0, 28.0), (38.0, 30.0), (-38.0, 30.0), (-40.0, 28.0), (-40.0, -28.0)]), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-20.0, -10.0), (20.0, -10.0), (-20.0, 10.0), (20.0, 10.0)])
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING + RIB_WIDTH), z=PLATE_THICKNESS)
s3d.join(plate, ribs)