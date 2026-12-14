import sand3d as s3d

MAIN_RADIUS = 38.1
MAIN_LENGTH = 50.8
BAR_HALF_LENGTH = 203.2
BAR_HALF_THICKNESS = 19.05
BAR_DEPTH = 38.1
BAR_CENTER_Z = MAIN_LENGTH + BAR_DEPTH / 2
END_LUG_RADIUS = 25.4
END_LUG_LENGTH = 25.4
END_LUG_FILLET = 6.35

body = s3d.cylinder("body", 2 * MAIN_RADIUS, MAIN_LENGTH)
bar_frame = s3d.Frame((0, 0, BAR_CENTER_Z), normal=(1, 0, 0))
bar = s3d.extrude("bar", s3d.circle(2 * BAR_HALF_THICKNESS), 2 * BAR_HALF_LENGTH, both=True, on=bar_frame)
body = s3d.join(body, bar)
lug_profile = s3d.circle(2 * END_LUG_RADIUS)
lug_frame = s3d.Frame((BAR_HALF_LENGTH, 0, BAR_CENTER_Z), normal=(1, 0, 0))
lug = s3d.extrude("lug", lug_profile, END_LUG_LENGTH, on=lug_frame)
lug = s3d.fillet(lug, END_LUG_FILLET, edges="all")
other_lug = s3d.transform(s3d.copy(lug), mirror="x")
body = s3d.join(body, lug, other_lug)