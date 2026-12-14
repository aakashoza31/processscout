import sand3d as s3d

SIDE = 25.4
PIP_RADIUS = 2.54
PIP_DEPTH = 5.08
PIP_OFFSET = 7.5

body = s3d.box("Die", SIDE, SIDE, SIDE)

s3d.hole(body, PIP_RADIUS * 2, depth=PIP_DEPTH, on=[
    s3d.Frame((-PIP_OFFSET, -PIP_OFFSET, SIDE), normal=(0, 0, 1)),
    s3d.Frame(( PIP_OFFSET, -PIP_OFFSET, SIDE), normal=(0, 0, 1)),
    s3d.Frame((-PIP_OFFSET,  PIP_OFFSET, SIDE), normal=(0, 0, 1)),
    s3d.Frame(( PIP_OFFSET,  PIP_OFFSET, SIDE), normal=(0, 0, 1)),
])
s3d.hole(body, PIP_RADIUS * 2, depth=PIP_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(body, PIP_RADIUS * 2, depth=PIP_DEPTH, on=[
    s3d.Frame((-PIP_OFFSET, -SIDE / 2, SIDE / 2 - PIP_OFFSET), normal=(0, -1, 0)),
    s3d.Frame(( PIP_OFFSET, -SIDE / 2, SIDE / 2 - PIP_OFFSET), normal=(0, -1, 0)),
    s3d.Frame((0, -SIDE / 2, SIDE / 2), normal=(0, -1, 0)),
    s3d.Frame((-PIP_OFFSET, -SIDE / 2, SIDE / 2 + PIP_OFFSET), normal=(0, -1, 0)),
    s3d.Frame(( PIP_OFFSET, -SIDE / 2, SIDE / 2 + PIP_OFFSET), normal=(0, -1, 0)),
])
s3d.hole(body, PIP_RADIUS * 2, depth=PIP_DEPTH, on=[
    s3d.Frame((-PIP_OFFSET, SIDE / 2, SIDE / 2 - PIP_OFFSET), normal=(0, 1, 0)),
    s3d.Frame((0, SIDE / 2, SIDE / 2), normal=(0, 1, 0)),
    s3d.Frame(( PIP_OFFSET, SIDE / 2, SIDE / 2 + PIP_OFFSET), normal=(0, 1, 0)),
])
s3d.hole(body, PIP_RADIUS * 2, depth=PIP_DEPTH, on=[
    s3d.Frame((-SIDE / 2, -PIP_OFFSET, SIDE / 2 - PIP_OFFSET), normal=(-1, 0, 0)),
    s3d.Frame((-SIDE / 2, 0, SIDE / 2 - PIP_OFFSET), normal=(-1, 0, 0)),
    s3d.Frame((-SIDE / 2, PIP_OFFSET, SIDE / 2 - PIP_OFFSET), normal=(-1, 0, 0)),
    s3d.Frame((-SIDE / 2, -PIP_OFFSET, SIDE / 2 + PIP_OFFSET), normal=(-1, 0, 0)),
    s3d.Frame((-SIDE / 2, 0, SIDE / 2 + PIP_OFFSET), normal=(-1, 0, 0)),
    s3d.Frame((-SIDE / 2, PIP_OFFSET, SIDE / 2 + PIP_OFFSET), normal=(-1, 0, 0)),
])
s3d.hole(body, PIP_RADIUS * 2, depth=PIP_DEPTH, on=[
    s3d.Frame((SIDE / 2, -PIP_OFFSET, SIDE / 2 - PIP_OFFSET), normal=(1, 0, 0)),
    s3d.Frame((SIDE / 2, PIP_OFFSET, SIDE / 2 + PIP_OFFSET), normal=(1, 0, 0)),
])