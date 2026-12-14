import sand3d as s3d

OUTER_WIDTH = 2200
OUTER_HEIGHT = 2200
INNER_WIDTH = 2000
INNER_HEIGHT = 2000
TUBE_LENGTH = 4250
BOSS_RADIUS = 210.02
BOSS_LENGTH = 150
BOSS_CENTER_Y = 918.75
BOSS_CENTER_Z = -44.37

outer = s3d.box("Rectangular hollow extrusion", OUTER_WIDTH, OUTER_HEIGHT, TUBE_LENGTH)
opening = s3d.box("opening tool", INNER_WIDTH, INNER_HEIGHT, TUBE_LENGTH + 2)
s3d.cut(outer, opening)
boss = s3d.cylinder("Side circular extrusion", 2 * BOSS_RADIUS, BOSS_LENGTH)
boss = s3d.at(boss, x=OUTER_WIDTH / 2, y=BOSS_CENTER_Y - OUTER_HEIGHT / 2, z=BOSS_CENTER_Z + TUBE_LENGTH / 2, ry=90)
s3d.join(outer, boss)
s3d.transform(outer, y=-OUTER_HEIGHT / 2, z=TUBE_LENGTH / 2)