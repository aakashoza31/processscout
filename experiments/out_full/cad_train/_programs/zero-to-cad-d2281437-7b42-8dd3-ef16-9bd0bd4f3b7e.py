import sand3d as s3d

OUTER_WIDTH = 70.0
OUTER_LENGTH = 45.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 3.0
RIB_SPACING = 8.0
TOP_FILLET_RADIUS = 2.0
INNER_MARGIN = 10.0

# Slightly extend each rib inward so its union with the plate is robust.
RIB_OVERLAP = 0.1

def rib_row(name, w, d, frames):
    return s3d.at(s3d.box(name, w, d, RIB_WIDTH), on=frames)

plate = s3d.at(s3d.box("Plate", OUTER_WIDTH, OUTER_LENGTH, BASE_THICKNESS), z=1.5)
s3d.pocket(plate, s3d.rect(OUTER_WIDTH - INNER_MARGIN, OUTER_LENGTH - INNER_MARGIN), depth=BASE_THICKNESS / 2)
s3d.fillet(plate, TOP_FILLET_RADIUS, edges="top")
y_frames = s3d.grid(1, int(OUTER_LENGTH / RIB_SPACING) + 1, 0, RIB_SPACING)
x_frames = s3d.grid(int(OUTER_LENGTH / RIB_SPACING) + 1, 1, RIB_SPACING, 0)
ribs = [
    rib_row("Long-side ribs", RIB_HEIGHT + 2 * RIB_OVERLAP, RIB_WIDTH, y_frames.move(x=-(OUTER_WIDTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP), z=0)),
    rib_row("Long-side ribs", RIB_HEIGHT + 2 * RIB_OVERLAP, RIB_WIDTH, y_frames.move(x=OUTER_WIDTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP, z=0)),
    rib_row("Long-side ribs", RIB_HEIGHT + 2 * RIB_OVERLAP, RIB_WIDTH, y_frames.move(x=-(OUTER_WIDTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP), z=BASE_THICKNESS)),
    rib_row("Long-side ribs", RIB_HEIGHT + 2 * RIB_OVERLAP, RIB_WIDTH, y_frames.move(x=OUTER_WIDTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP, z=BASE_THICKNESS)),
    rib_row("Short-side ribs", RIB_WIDTH, RIB_HEIGHT + 2 * RIB_OVERLAP, x_frames.move(y=-(OUTER_LENGTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP), z=0)),
    rib_row("Short-side ribs", RIB_WIDTH, RIB_HEIGHT + 2 * RIB_OVERLAP, x_frames.move(y=OUTER_LENGTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP, z=0)),
    rib_row("Short-side ribs", RIB_WIDTH, RIB_HEIGHT + 2 * RIB_OVERLAP, x_frames.move(y=-(OUTER_LENGTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP), z=BASE_THICKNESS)),
    rib_row("Short-side ribs", RIB_WIDTH, RIB_HEIGHT + 2 * RIB_OVERLAP, x_frames.move(y=OUTER_LENGTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP, z=BASE_THICKNESS)),
]
s3d.join(plate, ribs)