import sand3d as s3d


def four_wheel_trolley():
    wheel_assembly = wheel_assembly_body()
    part_d_body = spinning_body(wheel_assembly, "part_d_body", x=84.14, y=-33.62, z=19.78, rx=-90)
    return s3d.assembly("four_wheel_trolley", wheel_assembly, part_d_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_d_body = s3d.at(part_d_body_body(name), on=frame)
    s3d.joint(f"{name}_spin", part_d_body, frame, kind="continuous")
    return part_d_body


def wheel_assembly_body():
    small_wheel_1 = s3d.transform(small_wheel("small_wheel_1"), x=84.14, y=-30, z=19.78, rx=90)
    wheel_axle_1 = s3d.transform(wheel_axle("wheel_axle_1"), x=-83.36, y=0.01, z=19.78, rx=90)
    large_wheel_1 = s3d.transform(large_wheel("large_wheel_1"), x=-83.36, y=-32.49, z=19.78, rx=90)
    large_wheel_2 = s3d.transform(large_wheel("large_wheel_2"), x=-83.36, y=32.51, z=19.78, rx=-90)
    small_wheel_2 = s3d.transform(small_wheel("small_wheel_2"), x=-83.36, y=-29.36, z=19.78, rx=90)
    wheel_axle_2 = s3d.transform(wheel_axle("wheel_axle_2"), x=-83.36, y=0.01, z=19.78, rx=90)
    wheel_axle_3 = s3d.transform(wheel_axle("wheel_axle_3"), x=84.14, y=-0.62, z=19.78, rx=90)
    small_wheel_3 = s3d.transform(small_wheel("small_wheel_3"), x=-83.36, y=29.39, z=19.78, rx=-90)
    small_wheel_4 = s3d.transform(small_wheel("small_wheel_4"), x=84.14, y=28.75, z=19.78, rx=-90)
    return s3d.group(
        "wheel_assembly",
        small_wheel_1,
        wheel_axle_1,
        large_wheel_1,
        large_wheel_2,
        small_wheel_2,
        wheel_axle_2,
        wheel_axle_3,
        small_wheel_3,
        small_wheel_4,
    )


def part_d_body_body(name):
    part_d_body_piece = s3d.transform(part_d(f"{name}_piece"), x=-84.14, y=-19.61, z=33, rx=90)
    return s3d.group(name, part_d_body_piece)


def small_wheel(name, diameter=34.25, disk_t=4.25, hub_d=6.3, bore_d=3.4, lower_l=6.59, upper_l=2):
    disk = s3d.at(s3d.extrude("wheel disk", s3d.circle(diameter), disk_t, both=True), z=2.29)
    lower = s3d.at(s3d.extrude("lower shaft", s3d.circle(hub_d), lower_l, both=True), z=-3.08)
    upper = s3d.at(s3d.extrude("upper shaft", s3d.circle(hub_d), upper_l, both=True), z=5.38)
    wheel = s3d.join(disk, lower, upper)
    s3d.hole(wheel, bore_d)
    return wheel


def wheel_axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.2), 66.0, both=True))


def large_wheel(name, outer_d=39.5, bore_d=17.3, core_d=3.57, shaft_d=6.25, height=25, hub_height=17, bore_depth=13):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(outer_d), hub_height), z=height / 2 - hub_height)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(shaft_d), height - hub_height), z=-height / 2)
    wheel = s3d.join(wheel, stem)
    wheel = stepped_bore(wheel, core_d, bore_d, bore_depth)
    return wheel


def stepped_bore(wheel, core_d, bore_d, bore_depth):
    wheel = s3d.hole(wheel, core_d, on=wheel.face("top"))
    return s3d.hole(wheel, bore_d, depth=bore_depth, on=wheel.face("top"))


def part_d(
    name,
    length=237.44,
    width=41.28,
    height=55.23,
    neck_width=20,
    neck_top=-10.61,
    neck_bottom=-21.61,
    end_top=-7.61,
    pin_d=4,
    pin_left=-83.36,
    pin_right=84.14,
    pin_z=-19.61,
    bore_d=19.05,
    bore_length=50.8,
    bore_z=4.14,
):
    a = length / 2
    b = height / 2
    side = s3d.poly(
        [
            (-a, -b),
            (-a, b - 2),
            s3d.spline(
                [(-a, b - 2), (-100, b), (-83, b), (-65, 17), (-42, -1), (-25, neck_top)], tangents=((1, 0), (1, 0))
            ),
            (58, neck_top),
            s3d.spline(
                [(58, neck_top), (70, end_top), (91, end_top), (106, -14), (a, -25)], tangents=((1, 0), (0, -1))
            ),
            (a, -b),
            (78, -b),
            s3d.spline([(78, -b), (68, -25), (58, neck_bottom)], tangents=((-1, 0), (-1, 0))),
            (-25, neck_bottom),
            s3d.spline([(-25, neck_bottom), (-48, -25), (-67, -b)], tangents=((-1, 0), (-1, 0))),
        ]
    )
    ob = s3d.at(s3d.extrude(name, side, width, both=True), rx=90)
    plan = s3d.poly(
        [
            (-a, -16),
            s3d.spline(
                [(-a, -16), (-97, -width / 2), (-65, -width / 2), (-20, -neck_width / 2)], tangents=((1, -0.3), (1, 0))
            ),
            (58, -neck_width / 2),
            s3d.spline([(58, -neck_width / 2), (77, -width / 2), (94, -width / 2), (a, -6)], tangents=((1, 0), (1, 1))),
            (a, 6),
            s3d.spline([(a, 6), (94, width / 2), (77, width / 2), (58, neck_width / 2)], tangents=((-1, 1), (-1, 0))),
            (-20, neck_width / 2),
            s3d.spline(
                [(-20, neck_width / 2), (-65, width / 2), (-97, width / 2), (-a, 16)], tangents=((-1, 0), (-1, -0.3))
            ),
        ]
    )
    tool = s3d.extrude("plan", plan, height * 2, both=True)
    ob = s3d.intersect(ob, tool)
    cross_pin(ob, pin_d, pin_left, pin_z)
    cross_pin(ob, pin_d, pin_right, pin_z)
    s3d.hole(ob, bore_d, depth=bore_length, on=s3d.Frame((-a, 0, bore_z), normal=(-1, 0, 0)))
    return ob


def cross_pin(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))
