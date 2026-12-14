import sand3d as s3d

OUTER_X = 564
INNER_X = 264
TOP_Y = 500
BOTTOM_Y = -500
NOTCH_Y = -400
EXTRUSION_DEPTH = 12
EXTRUSION_OFFSET = 25

profile = s3d.poly([(-OUTER_X, TOP_Y), (OUTER_X, TOP_Y), (OUTER_X, BOTTOM_Y), (-INNER_X, BOTTOM_Y), (-INNER_X, NOTCH_Y), (-OUTER_X, NOTCH_Y)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
part = s3d.at(part, x=0, y=0, z=0)
