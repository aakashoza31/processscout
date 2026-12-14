import sand3d as s3d

BAR_WIDTH = 10.0
BAR_HEIGHT = 10.0
BAR_LENGTH = 250.0
CUT_DEPTH = 25.0
CUT_RADIUS_SMALL = 1.5
CUT_RADIUS_LARGE = 2.5

bar = s3d.box("ParametricBar", BAR_WIDTH, BAR_HEIGHT, BAR_LENGTH)
s3d.hole(bar, CUT_RADIUS_SMALL * 2, depth=CUT_DEPTH, on=s3d.Frame((BAR_WIDTH / 2, -1.0, 140.5), normal=(-1, 0, 0)))
s3d.hole(bar, CUT_RADIUS_SMALL * 2, depth=CUT_DEPTH, on=s3d.Frame((BAR_WIDTH / 2, -1.0, 109.5), normal=(-1, 0, 0)))
s3d.hole(bar, CUT_RADIUS_SMALL * 2, depth=CUT_DEPTH, on=s3d.Frame((BAR_WIDTH / 2, 0.0, 235.0), normal=(-1, 0, 0)))
s3d.hole(bar, CUT_RADIUS_SMALL * 2, depth=CUT_DEPTH, on=s3d.Frame((BAR_WIDTH / 2, 0.0, 15.0), normal=(-1, 0, 0)))
s3d.hole(bar, CUT_RADIUS_SMALL * 2, depth=CUT_DEPTH, on=s3d.Frame((0.0, BAR_HEIGHT / 2, 245.0), normal=(0, -1, 0)))
s3d.hole(bar, CUT_RADIUS_SMALL * 2, depth=CUT_DEPTH, on=s3d.Frame((0.0, BAR_HEIGHT / 2, 5.0), normal=(0, -1, 0)))
s3d.hole(bar, CUT_RADIUS_LARGE * 2, depth=CUT_DEPTH, on=s3d.Frame((0.0, BAR_HEIGHT / 2, 215.0), normal=(0, -1, 0)))
s3d.hole(bar, CUT_RADIUS_LARGE * 2, depth=CUT_DEPTH, on=s3d.Frame((0.0, BAR_HEIGHT / 2, 189.0), normal=(0, -1, 0)))
s3d.hole(bar, CUT_RADIUS_LARGE * 2, depth=CUT_DEPTH, on=s3d.Frame((0.0, BAR_HEIGHT / 2, 61.0), normal=(0, -1, 0)))
s3d.hole(bar, CUT_RADIUS_LARGE * 2, depth=CUT_DEPTH, on=s3d.Frame((0.0, BAR_HEIGHT / 2, 35.0), normal=(0, -1, 0)))