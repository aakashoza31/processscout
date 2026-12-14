import math
import sand3d as s3d


def pinwheel_mechanism():
    fixed_support = fixed_support_body()
    swinging_bracket = pivoting_bracket(fixed_support, "swinging_bracket", x=-48.07, y=9.97, z=15.47, rx=90)
    sliding_carriage = carriage(fixed_support, "sliding_carriage", x=-27.57, y=-9.61, z=15.47, rx=90, ry=-2.27)
    inner_carriage = carriage(sliding_carriage, "inner_carriage", x=20.5, z=0.47, rz=0.17, range=(-0.5, 0))
    axle_carrier = axle(sliding_carriage, "axle_carrier", x=20.5, z=15, rx=180, rz=0.03)
    return s3d.assembly(
        "pinwheel_mechanism", fixed_support, swinging_bracket, sliding_carriage, inner_carriage, axle_carrier
    )


def pivoting_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket = s3d.at(mounting_bracket_body(name, rz=0.51, x=-10.53, y=3.03, z=9.8), on=frame)
    s3d.joint(f"{name}_spin", bracket, frame, kind="continuous")
    return bracket


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 0.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(mounting_bracket_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", carriage_body, frame, kind="continuous")
    return carriage_body


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle_body = s3d.at(axle_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", axle_body, frame, kind="prismatic", range=(-0.2, 0))
    s3d.joint(f"{name}_spin", axle_body, frame, kind="continuous")
    return axle_body


def fixed_support_body():
    mounting_bracket_1 = s3d.transform(mounting_bracket("mounting_bracket_1"), x=-38.07, y=0.17, z=18.59)
    mounting_bracket_2 = s3d.transform(mounting_bracket("mounting_bracket_2"), x=37.28, y=-0.17, z=34.2, ry=-44.98)
    mounting_bracket_3 = s3d.transform(mounting_bracket("mounting_bracket_3"), x=21.46, y=-0.31, z=23.8, ry=-22.45)
    roller_sleeve_1 = s3d.transform(roller_sleeve("roller_sleeve_1"), x=-12.09, y=0.11, z=75.18)
    roller_sleeve_2 = s3d.transform(roller_sleeve("roller_sleeve_2"), x=15.72, y=0.11, z=63.93)
    roller_sleeve_3 = s3d.transform(roller_sleeve("roller_sleeve_3"), x=7.44, y=0.11, z=83.46)
    perforated_wheel_1 = s3d.transform(perforated_wheel("perforated_wheel_1"), x=1.82, y=-19.89, z=69.56, ry=22.03)
    mounting_bracket_7 = s3d.transform(
        mounting_bracket("mounting_bracket_7"), x=52.33, y=0, z=68.13, rx=180, ry=-89.68, rz=180
    )
    roller_sleeve_4 = s3d.transform(roller_sleeve("roller_sleeve_4"), x=-3.81, y=-0.89, z=55.65)
    mounting_bracket_8 = s3d.transform(mounting_bracket("mounting_bracket_8"), x=48.27, y=-0.2, z=49.85, ry=-65.32)
    perforated_wheel_2 = s3d.transform(perforated_wheel("perforated_wheel_2"), x=1.82, y=20.11, z=69.56, ry=22.03)
    return s3d.group(
        "fixed_support",
        mounting_bracket_1,
        mounting_bracket_2,
        mounting_bracket_3,
        roller_sleeve_1,
        roller_sleeve_2,
        roller_sleeve_3,
        perforated_wheel_1,
        mounting_bracket_7,
        roller_sleeve_4,
        mounting_bracket_8,
        perforated_wheel_2,
    )


def mounting_bracket_body(name, x=10, y=3.12, z=-9.8, rz=0):
    piece = s3d.transform(mounting_bracket(f"{name}_piece"), x=x, y=y, z=z, rx=-90, rz=rz)
    return s3d.group(name, piece)


def axle_carrier_body(name):
    piece = s3d.transform(axle_rod(f"{name}_piece"), y=0, z=25, rx=90)
    return s3d.group(name, piece)


def mounting_bracket(
    name,
    width=25,
    length=50,
    plate_t=5,
    boss_h=7,
    step=5,
    neck_length=20,
    window=5,
    rib_width=13,
    rib_t=5,
    rib_radius=4,
    bore=2,
    edge_r=0.5,
    base_z=-5.62,
):
    end_left = -width / 2 + step
    mid_right = width / 2 - step - edge_r
    outline = s3d.poly(
        [
            (-width / 2, -neck_length / 2),
            (end_left, -neck_length / 2),
            (end_left, -length / 2),
            (width / 2, -length / 2),
            (width / 2, -neck_length / 2),
            (mid_right, -neck_length / 2),
            (mid_right, neck_length / 2),
            (width / 2, neck_length / 2),
            (width / 2, length / 2),
            (end_left, length / 2),
            (end_left, neck_length / 2),
            (-width / 2, neck_length / 2),
        ],
        fillet=2 * edge_r,
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), z=base_z)
    s3d.fillet(plate, edge_r, edges="top bottom")
    cut_windows(plate, window, length, plate_t, base_z)
    cut_bores(plate, width, length, plate_t, base_z, bore)
    rib = arched_rib(rib_width, rib_t, boss_h, rib_radius, base_z + plate_t, -edge_r * 3)
    s3d.join(plate, rib)
    return plate


def cut_windows(ob, window, length, t, z):
    frames = s3d.grid(1, 2, 0, length - 2 * window).move(z=z + t)
    s3d.pocket(ob, s3d.rect(window, window), depth=t, on=frames)


def cut_bores(ob, width, length, t, z, d):
    s3d.hole(ob, d, on=s3d.Frame((-width / 2 + t / 2, 0, z + t / 2), (0, 1, 0)))
    s3d.hole(ob, d, on=s3d.Frame((width / 2 - d, -length / 2, z + t / 2), (0, -1, 0)))


def arched_rib(w, t, h, r, z, x):
    shoulder = z + h - r
    profile = s3d.poly(
        [
            (-w / 2, z),
            (w / 2, z),
            (w / 2, shoulder),
            s3d.arc(center=(w / 2 - r, shoulder), r=r, start=0, end=90),
            (-w / 2 + r, z + h),
            s3d.arc(center=(-w / 2 + r, shoulder), r=r, start=90, end=180),
        ]
    )
    ob = s3d.extrude("rib", profile, t, both=True)
    s3d.fillet(ob, t / 10, edges="top bottom")
    return s3d.at(ob, rx=90, x=x)


def roller_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(9.0), 36.0, both=True)
    s3d.hole(ob, 4.5)
    return s3d.at(ob, rx=90)


def perforated_wheel(name, diameter=100, thickness=4, large_d=20, small_d=4.5, center_d=6.5):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, large_d, on=s3d.ring(8, 35))
    s3d.hole(plate, small_d, on=s3d.ring(4, 15))
    s3d.hole(plate, center_d)
    tabs = s3d.at(s3d.extrude("tab", s3d.rect(4, 4, r=1), thickness, both=True), on=s3d.ring(16, 51.4))
    s3d.join(plate, tabs)
    return s3d.at(plate, rx=90)


def axle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(1.9), 50.0, both=True), rx=90)
