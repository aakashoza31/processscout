import sand3d as s3d

LENGTH = 150.0
HEIGHT = 75.0
THICKNESS = 4.8
RECESS_START = 68.0
RECESS_END = 73.0
RECESS_DEPTH = 2.0
FILLET_RADIUS = 2.0

plate = s3d.extrude("plate", s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2 - FILLET_RADIUS, 0), s3d.arc(center=(LENGTH / 2 - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0), (LENGTH / 2, THICKNESS - FILLET_RADIUS), s3d.arc(center=(LENGTH / 2 - FILLET_RADIUS, THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (-LENGTH / 2, THICKNESS)]), HEIGHT)
plate = s3d.at(plate, rx=90, y=HEIGHT / 2)
s3d.pocket(plate, s3d.rect(RECESS_END - RECESS_START, HEIGHT + 2), depth=RECESS_DEPTH, on=plate.face("top").move(x=(RECESS_START + RECESS_END) / 2))