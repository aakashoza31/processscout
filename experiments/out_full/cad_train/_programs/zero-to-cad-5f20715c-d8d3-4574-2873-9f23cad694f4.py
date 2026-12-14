import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_HEIGHT = 25.0
STEP_HEIGHT = 10.0
STEP_REDUCTION = 0.6
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_RATIO = 0.5
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0

outer_radius = OUTER_DIAMETER / 2
step_radius = outer_radius * STEP_REDUCTION
total_height = BASE_HEIGHT + STEP_HEIGHT
hole_offset = outer_radius * HOLE_OFFSET_RATIO

# Revolve about the local Z axis, then orient the part so its axis is Y,
# as in the source.
main_block = s3d.revolve(
    "MainBlock",
    s3d.poly([
        (0, 0),
        (outer_radius, 0),
        (outer_radius, BASE_HEIGHT),
        s3d.arc(
            center=(outer_radius - FILLET_RADIUS, BASE_HEIGHT),
            r=FILLET_RADIUS,
            start=0,
            end=90,
        ),
        (step_radius, total_height),
        (0, total_height),
    ]),
)
main_block = s3d.transform(main_block, rx=-90)

boss = s3d.at(
    s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT),
    x=0,
    y=total_height,
    z=0,
)
s3d.join(main_block, boss)

hole_frame = s3d.Frame(
    (hole_offset, total_height / 2, BASE_HEIGHT + STEP_HEIGHT / 2),
    normal=(0, 1, 0),
)
s3d.hole(main_block, HOLE_DIAMETER, on=hole_frame)
