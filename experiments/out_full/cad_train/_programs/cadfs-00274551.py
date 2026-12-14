import sand3d as s3d

BASE_RADIUS = 34.5
TAPER_TOP_RADIUS = 22
TAPER_HEIGHT = 45
BASE_CYLINDER_RADIUS = 32.5
BASE_CYLINDER_HEIGHT = 25
NECK_RADIUS = 19.5
NECK_HEIGHT = 25
BOTTOM_RECESS_RADIUS = 29
BOTTOM_RECESS_DEPTH = 25.4
BORE_RADIUS = 16.29

lower = s3d.cylinder("Part", BASE_CYLINDER_RADIUS * 2, BASE_CYLINDER_HEIGHT)
taper = s3d.at(s3d.cone("Taper", BASE_RADIUS * 2, TAPER_HEIGHT, d2=TAPER_TOP_RADIUS * 2), z=BASE_CYLINDER_HEIGHT)
neck = s3d.at(s3d.cylinder("Neck", NECK_RADIUS * 2, NECK_HEIGHT), z=BASE_CYLINDER_HEIGHT + TAPER_HEIGHT)
s3d.join(lower, taper, neck)
s3d.hole(lower, BORE_RADIUS * 2)
recess_tool = s3d.cylinder("Recess tool", BOTTOM_RECESS_RADIUS * 2, BOTTOM_RECESS_DEPTH)
s3d.cut(lower, s3d.at(recess_tool, z=0))
s3d.transform(lower, z=BASE_CYLINDER_HEIGHT)
