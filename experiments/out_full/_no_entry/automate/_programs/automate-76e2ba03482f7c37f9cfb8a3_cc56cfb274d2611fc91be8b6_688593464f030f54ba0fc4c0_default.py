import sand3d as s3d


def adjustable_support_post():
    part_b = part_b_body()
    sliding_pin = locking_pin(part_b, "sliding_pin", x=25.56, y=0.02, z=2311.35, rx=90)
    upper_pivot_pin = pivot_pin(part_b, "upper_pivot_pin", x=-22.1, y=0.02, z=2412.95, rx=90)
    lower_pivot_pin = pivot_pin(part_b, "lower_pivot_pin", x=-25.49, y=0.02, z=26.94, rx=90)
    return s3d.assembly("adjustable_support_post", part_b, sliding_pin, upper_pivot_pin, lower_pivot_pin)


def locking_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(pin_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin, frame, kind="prismatic", range=(-10.2, 10.2))
    return pin


def pivot_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(pin_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin, frame, kind="prismatic", range=(-10.2, 10.2))
    s3d.joint(f"{name}_spin", pin, frame, kind="continuous")
    return pin


def part_b_body():
    curved_pin_1 = s3d.transform(curved_pin("part_b_body_curved_pin_1"), x=25.56, y=0.02, z=26.94, rx=90)
    curved_pin_2 = s3d.transform(curved_pin("part_b_body_curved_pin_2"), x=25.56, y=0.02, z=128.54, rx=90)
    support_post_piece = s3d.transform(support_post("part_b_body_support_post"), x=0.02, y=25.42, z=1219.15)
    curved_pin_5 = s3d.transform(curved_pin("part_b_body_curved_pin_5"), x=25.31, y=0.02, z=26.94, rx=90)
    curved_pin_6 = s3d.transform(curved_pin("part_b_body_curved_pin_6"), x=25.56, y=0.02, z=2412.95, rx=90)
    curved_pin_8 = s3d.transform(curved_pin("part_b_body_curved_pin_8"), x=-22.24, y=0.02, z=2311.35, rx=90)
    curved_pin_9 = s3d.transform(curved_pin("part_b_body_curved_pin_9"), x=-25.34, y=0.02, z=128.54, rx=90)
    return s3d.group(
        "part_b_body",
        curved_pin_1,
        curved_pin_2,
        support_post_piece,
        curved_pin_5,
        curved_pin_6,
        curved_pin_8,
        curved_pin_9,
    )


def pin_body(name):
    piece = curved_pin(f"{name}_piece")
    return s3d.group(name, piece)


def curved_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.18), 101.6, both=True))


def support_post(name, w=105.06, d=50.8, h=2438.4):
    post = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return post
