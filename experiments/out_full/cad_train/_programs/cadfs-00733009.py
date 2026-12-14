import sand3d as s3d
BASE_WIDTH = 5.65
BASE_HEIGHT = 38.1
BASE_DEPTH = 31.75
HOOK_DEPTH = 6.35
HOOK_Z_OFFSET = 25.4
BASE_X = -7.12
# The hook profile is the source's six-point outline in XY relative to the overall bounding-box centre, rounded to 0.01 mm; its left edge overlaps the plate by 0.01 mm for a clean union.
HOOK_PROFILE = [(-4.30, 13.97), (3.33, 13.97), (9.94, 8.70), (9.94, -8.70), (3.33, -13.97), (-4.30, -13.97)]
base = s3d.at(s3d.extrude("Mesh", s3d.rect(BASE_WIDTH, BASE_HEIGHT), BASE_DEPTH), x=BASE_X)
hook = s3d.at(s3d.extrude("Hook", s3d.poly(HOOK_PROFILE), HOOK_DEPTH), z=HOOK_Z_OFFSET)
s3d.join(base, hook)