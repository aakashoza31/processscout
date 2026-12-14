import sand3d as s3d

THICKNESS = 4.0
STEM_HALF_WIDTH = 10.0
STEM_BOTTOM = -55.0
STEM_TOP = 55.0
BAR_BOTTOM = 12.5
BAR_TOP = 32.5
BAR_HALF_WIDTH = 52.5
LOBE_RADIUS = 10.0
LOBE_OFFSET = 10.0

stem = s3d.extrude("Stem", s3d.rect(STEM_HALF_WIDTH * 2, STEM_TOP - STEM_BOTTOM), THICKNESS * 1.0375, on=s3d.Frame((0, (STEM_BOTTOM + STEM_TOP) / 2, 0)))
bar = s3d.extrude("Bar", s3d.rect(BAR_HALF_WIDTH * 2, BAR_TOP - BAR_BOTTOM), THICKNESS * 1.0375, on=s3d.Frame((0, (BAR_BOTTOM + BAR_TOP) / 2, 0)))
s3d.join(stem, bar)
lobe_frames = [s3d.Frame((-52.5, 22.5, 0)), s3d.Frame((-42.5, 32.5, 0)), s3d.Frame((-42.5, 12.5, 0)), s3d.Frame((52.5, 22.5, 0)), s3d.Frame((42.5, 32.5, 0)), s3d.Frame((42.5, 12.5, 0)), s3d.Frame((-10.0, 65.0, 0)), s3d.Frame((10.0, 65.0, 0)), s3d.Frame((0.0, 75.0, 0)), s3d.Frame((-10.0, -65.0, 0)), s3d.Frame((10.0, -65.0, 0)), s3d.Frame((0.0, -75.0, 0))]
lobe = s3d.extrude("Lobe", s3d.circle(LOBE_RADIUS * 2 + 0.4), THICKNESS * 1.0375)
lobes = s3d.at(lobe, on=lobe_frames)
s3d.join(stem, lobes)