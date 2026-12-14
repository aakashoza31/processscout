import sand3d as s3d

PATH_END_X = 449.822
PATH_END_Z = -162.033
SPLINE_MID_X = 211.78
SPLINE_MID_Z = -29.6
START_DX = 451.23
START_DZ = -19.15
END_DX = 448.47
END_DZ = -299.27
OUTER_RADIUS = 20
INNER_RADIUS = 18

path = s3d.spline([(0, 0, 0), (SPLINE_MID_X, 0, SPLINE_MID_Z), (PATH_END_X, 0, PATH_END_Z)], tangents=((START_DX, 0, START_DZ), (END_DX, 0, END_DZ)))
tube = s3d.sweep("SweptTube", s3d.circle(2 * OUTER_RADIUS), path)
