import sand3d as s3d

PLATE_WIDTH = 45.0
PLATE_HEIGHT = 20.5
PLATE_DEPTH = 3.0
BOSS_DIAMETER = 16.0
BOSS_SPACING_HALF = 13.0
BOSS_DEPTH = 12.5
UPPER_TAB_WIDTH = 11.0
UPPER_TAB_BOTTOM = 34.5
UPPER_TAB_TOP = 37.5
UPPER_TAB_DEPTH = 4.0
LOWER_TAB_WIDTH = 9.0
LOWER_TAB_TOP = 19.0
LOWER_TAB_BOTTOM = 0.0
LOWER_TAB_DEPTH = 6.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH), y=-0.25, z=29.25, rx=90)
bosses = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_DEPTH), x=-BOSS_SPACING_HALF, y=-3.25, z=29.25, rx=-90)
bosses = [bosses, s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_DEPTH), x=BOSS_SPACING_HALF, y=-3.25, z=29.25, rx=-90)]
upper = s3d.at(s3d.extrude("UpperTab", s3d.rect(UPPER_TAB_WIDTH, UPPER_TAB_TOP-UPPER_TAB_BOTTOM), UPPER_TAB_DEPTH), y=0.75, z=(UPPER_TAB_BOTTOM+UPPER_TAB_TOP)/2, rx=90)
lower = s3d.at(s3d.extrude("LowerTab", s3d.rect(LOWER_TAB_WIDTH, LOWER_TAB_TOP-LOWER_TAB_BOTTOM), LOWER_TAB_DEPTH), y=-9.25, z=(LOWER_TAB_BOTTOM+LOWER_TAB_TOP)/2, rx=-90)
s3d.join(plate, bosses, upper, lower)