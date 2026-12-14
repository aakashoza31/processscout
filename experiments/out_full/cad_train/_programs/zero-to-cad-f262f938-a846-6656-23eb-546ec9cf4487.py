import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
CENTRAL_BOSS_DIAMETER = 30.0
CENTRAL_BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 8.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 3
HOLE_COLUMNS = 4
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 8.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 0.5
plate = s3d.extrude("plate", s3d.poly([(-39.2,-30),(39.2,-30),(40,-29.2),(40,29.2),(39.2,30),(-39.2,30),(-40,29.2),(-40,-29.2)]), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT), z=0)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=[(-30,-20),(-10,-20),(10,-20),(30,-20),(-30,0),(30,0),(-30,20),(-10,20),(10,20),(30,20)])
mounts = [(-32,-22),(32,-22),(-32,22),(32,22)]
underside = s3d.Frame((0,0,0), normal=(0,0,-1))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[underside.move(x=-32,y=-22),underside.move(x=32,y=-22),underside.move(x=-32,y=22),underside.move(x=32,y=22)], cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(6,5,RIB_SPACING,RIB_SPACING), z=0)
s3d.join(plate, ribs)
