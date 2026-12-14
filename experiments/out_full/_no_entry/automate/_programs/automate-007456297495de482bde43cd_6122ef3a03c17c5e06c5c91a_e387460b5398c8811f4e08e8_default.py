import sand3d as s3d


def sliding_ring():
    pin_support = pin_support_body()
    ring_carriage = carriage(pin_support, "ring_carriage", x=-56.59, y=-0.03, z=3.12, ry=-90)
    return s3d.assembly("sliding_ring", pin_support, ring_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ring_carriage = s3d.at(ring_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", ring_carriage, frame, kind="prismatic", range=(0, 12.6))
    s3d.joint(f"{name}_spin", ring_carriage, frame, kind="continuous")
    return ring_carriage


def pin_support_body():
    guide_pin_piece = s3d.transform(guide_pin("guide_pin"), x=-56.59, y=-0.03, z=3.12)
    return s3d.group("pin_support", guide_pin_piece)


def ring_carriage_body(name):
    ring_carriage_piece = s3d.transform(rotating_ring(f"{name}_piece"), z=-62.92, ry=90)
    return s3d.group(name, ring_carriage_piece)


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.2), 25.0, both=True), ry=90)


def rotating_ring(name, outer_d=125.65, inner_d=93.88, thickness=5, hole_d=3.5, pitch=109.73, hole_length=15.92):
    ring = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    s3d.hole(ring, inner_d, depth=thickness)
    cross_holes(ring, hole_d, pitch, hole_length)
    return ring


def cross_holes(ob, d, pitch, length):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.local(ob, ry=90))
    s3d.hole(ob, d, on=frames, depth=length)
