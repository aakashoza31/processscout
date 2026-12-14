import sand3d as s3d

LENGTH = 110.0
BODY_HEIGHT = 25.0
TOOTH_HEIGHT = 2.5
THICKNESS = 2.5
TOOTH_WIDTH = 10.0
TOOTH_GAP = 10.0
TOOTH_COUNT = 6

plate = s3d.extrude("Parametric toothed plate", s3d.rect(LENGTH, BODY_HEIGHT), THICKNESS)
tabs = s3d.at(
    s3d.extrude("edge tab", s3d.rect(TOOTH_WIDTH, TOOTH_HEIGHT), THICKNESS),
    on=s3d.grid(TOOTH_COUNT, 2, TOOTH_WIDTH + TOOTH_GAP, BODY_HEIGHT + TOOTH_HEIGHT),
)
s3d.join(plate, tabs)