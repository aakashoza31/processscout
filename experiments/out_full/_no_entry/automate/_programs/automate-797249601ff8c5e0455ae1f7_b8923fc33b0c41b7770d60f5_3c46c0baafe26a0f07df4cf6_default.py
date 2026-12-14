import sand3d as s3d


def drill_press():
    part_a = part_a_body()
    handwheel_rotor = handwheel(part_a, "handwheel_rotor", y=10, z=120, rx=-90)
    sliding_carriage = carriage(part_a, "sliding_carriage", x=-55, y=5, z=240)
    return s3d.assembly("drill_press", part_a, handwheel_rotor, sliding_carriage)


def handwheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(handwheel_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slider = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slider, frame, kind="prismatic", range=(-151.9, 78.1))
    return slider


def part_a_body():
    back_plate_piece = s3d.transform(back_plate("back_plate_piece"), y=5)
    back_plate_piece = s3d.at(back_plate_piece, x=0, y=0, z=120, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", back_plate_piece)


def handwheel_rotor_body(name):
    handwheel_rotor_piece = s3d.transform(
        feed_handwheel(f"{name}_piece"), x=-7.59, y=-11.48, z=-7.5, rx=90, ry=0, rz=-65.8
    )
    return s3d.group(name, handwheel_rotor_piece)


def sliding_carriage_body(name):
    sliding_carriage_piece = s3d.transform(slide_bar(f"{name}_piece"), x=55, y=-5, z=-83.11, rx=0, ry=0, rz=0)
    return s3d.group(name, sliding_carriage_piece)


def back_plate(name, w=120, d=20, h=240):
    t = d / 4
    web = s3d.at(s3d.extrude("web", s3d.rect(w, t), h, both=True), y=-d / 2 + t / 2)
    rail_profile = s3d.poly([(-w / 2, -d / 2), (-w / 2 + t, -d / 2), (-w / 2 + t, d / 2), (-w / 2, d / 2)])
    rail = s3d.extrude("rail", rail_profile, h, both=True)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    s3d.join(web, rail, twin)
    s3d.hole(web, 10, on=s3d.Frame(normal=(0, 1, 0)))
    return s3d.transform(web, mirror="y")


def feed_handwheel(
    name, width=45.5, thickness=15, height=65.15, shaft_d=10, shaft_length=7, shaft_x=-7.36, shaft_z=-11.62
):
    outline = wheel_outline(width, height)
    plate_depth = thickness - shaft_length
    wheel = s3d.at(s3d.extrude(name, outline, plate_depth, both=True), y=-shaft_length / 2, rx=90)
    shaft = s3d.at(
        s3d.cylinder("shaft", shaft_d, shaft_length), x=shaft_x, y=thickness / 2 - shaft_length, z=shaft_z, rx=-90
    )
    return s3d.join(wheel, shaft)


def wheel_outline(w, h):
    return s3d.spline(
        [
            (-0.147 * w, 0.5 * h),
            (-0.32 * w, 0.43 * h),
            (-0.45 * w, 0.23 * h),
            (-0.5 * w, -0.08 * h),
            (-0.44 * w, -0.36 * h),
            (-0.25 * w, -0.49 * h),
            (0.06 * w, -0.47 * h),
            (0.37 * w, -0.32 * h),
            (0.5 * w, -0.15 * h),
            (0.45 * w, 0.06 * h),
            (0.28 * w, 0.29 * h),
            (0.04 * w, 0.46 * h),
        ],
        closed=True,
    )


def slide_bar(name):
    return s3d.extrude(name, s3d.rect(110.0, 10.0), 10.0, both=True)
