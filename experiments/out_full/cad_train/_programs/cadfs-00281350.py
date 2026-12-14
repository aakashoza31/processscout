import sand3d as s3d

DISK_RADIUS = 8.875
DISK_THICKNESS = 0.5
PAD_HALF_CHORD = 1.5
PAD_CHORD_OFFSET = 6.15
PAD_ARC_RADIUS = 1.5
PAD_HEIGHT = 1.5
CHAMFER_WIDTH = 0.3

# The disk is centred in plan and starts on z=0.
disk = s3d.cylinder("Disk", 2 * DISK_RADIUS, DISK_THICKNESS)

# Semicircular arcs face outwards; the short straight edge is the inward chord.
def make_pad(side):
    center_x = side * (PAD_CHORD_OFFSET + PAD_ARC_RADIUS)
    if side > 0:
        profile = s3d.poly([
            s3d.arc(center=(center_x, 0), r=PAD_ARC_RADIUS, start=90, end=270),
            (center_x, -PAD_HALF_CHORD),
            (center_x, PAD_HALF_CHORD),
        ])
    else:
        profile = s3d.poly([
            s3d.arc(center=(center_x, 0), r=PAD_ARC_RADIUS, start=-90, end=90),
            (center_x, PAD_HALF_CHORD),
            (center_x, -PAD_HALF_CHORD),
        ])
    pad = s3d.extrude("RaisedPad", profile, PAD_HEIGHT - CHAMFER_WIDTH, on=s3d.Frame((0, 0, DISK_THICKNESS)))
    # The top chord alone retreats toward the arc at the pad's upper face.
    top = s3d.extrude("PadTop", profile, CHAMFER_WIDTH, taper=0, on=s3d.Frame((0, 0, DISK_THICKNESS + PAD_HEIGHT - CHAMFER_WIDTH)))
    return s3d.join(pad, top)

left = make_pad(-1)
right = make_pad(1)
s3d.join(disk, left, right)