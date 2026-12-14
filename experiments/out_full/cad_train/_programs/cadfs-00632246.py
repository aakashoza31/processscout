import sand3d as s3d

PLATE_WIDTH = 71.68
PLATE_HEIGHT = 76.25
PLATE_THICKNESS = 25.4
PLATE_OFFSET = 25.4
BOSS_RADIUS = 19.95
HOLE_RADIUS = 12.29
BOSS_DEPTH = 25.4

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_THICKNESS), PLATE_HEIGHT)
plate = s3d.at(plate, y=-PLATE_THICKNESS/2)
boss = s3d.at(s3d.cylinder("Boss", 2*BOSS_RADIUS, BOSS_DEPTH), rx=-90, y=0, z=PLATE_HEIGHT/2)
s3d.join(plate, boss)
s3d.hole(plate, 2*HOLE_RADIUS, on=s3d.Frame((0, BOSS_DEPTH, PLATE_HEIGHT/2), normal=(0,-1,0)))