import math
import sand3d as s3d


def adjustable_angle_fixture():
    base_assembly = base_assembly_body()
    moving_carriage = angle_adjuster(base_assembly, "moving_carriage", x=-1.57, y=-223.79, z=48.26, rx=-90)
    return s3d.assembly("adjustable_angle_fixture", base_assembly, moving_carriage)


def angle_adjuster(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", axis="normal", range=(-2.6, 0))
    s3d.joint(f"{name}_spin", moving_carriage, frame, kind="continuous", axis="normal")
    return moving_carriage


def base_assembly_body():
    pivot_bracket_1 = s3d.transform(pivot_bracket("pivot_bracket_1"), x=-1.57, y=34.23, z=45.96)
    tapered_locating_pin_1 = s3d.transform(tapered_locating_pin("tapered_locating_pin"), x=-49.07, y=-223.79, z=19.96)
    pivot_cap_1 = s3d.transform(pivot_cap("pivot_cap_1"), x=195.8, y=138.09, z=48.26)
    lower_slotted_plate_1 = s3d.transform(lower_slotted_plate("lower_slotted_plate"), x=-1.57, y=-1.28, z=7.46)
    pivot_bracket_6 = s3d.transform(pivot_bracket("pivot_bracket_6"), x=-1.57, y=184.21, z=45.96)
    pivot_bracket_7 = s3d.transform(pivot_bracket("pivot_bracket_7"), x=-1.57, y=-223.79, z=45.96)
    pivot_bracket_8 = s3d.transform(pivot_bracket("pivot_bracket_8"), x=-1.57, y=-73.79, z=45.96)
    pivot_cap_2 = s3d.transform(pivot_cap("pivot_cap_2"), x=-183.65, y=139.22, z=48.26)
    return s3d.group(
        "base_assembly",
        pivot_bracket_1,
        tapered_locating_pin_1,
        pivot_cap_1,
        lower_slotted_plate_1,
        pivot_bracket_6,
        pivot_bracket_7,
        pivot_bracket_8,
        pivot_cap_2,
    )


def moving_carriage_body(name):
    upper_slotted_plate_1 = s3d.transform(
        upper_slotted_plate(f"{name}_upper_slotted_plate"), x=5.1, y=-40.48, z=225.1, rx=90, rz=6.76
    )
    pivot_bracket_1 = s3d.transform(pivot_bracket(f"{name}_pivot_bracket_1"), x=0.27, y=-2.28, z=131.6, rx=-90, rz=6.76)
    headed_pivot_pin_1 = s3d.transform(
        headed_pivot_pin(f"{name}_headed_pivot_pin"), x=-43.65, y=-35.25, z=-18.4, rx=90, rz=6.76
    )
    pivot_bracket_2 = s3d.transform(pivot_bracket(f"{name}_pivot_bracket_2"), x=0.27, y=-2.28, z=-18.4, rx=-90, rz=6.76)
    pivot_bracket_3 = s3d.transform(pivot_bracket(f"{name}_pivot_bracket_3"), x=0.27, y=-2.28, z=281.6, rx=-90, rz=6.76)
    pivot_bracket_4 = s3d.transform(pivot_bracket(f"{name}_pivot_bracket_4"), x=0.27, y=-2.28, z=431.6, rx=-90, rz=6.76)
    pivot_rod_1 = s3d.transform(pivot_rod(f"{name}_pivot_rod"), x=0, y=0, z=206.6, rx=90)
    return s3d.group(
        name,
        upper_slotted_plate_1,
        pivot_bracket_1,
        headed_pivot_pin_1,
        pivot_bracket_2,
        pivot_bracket_3,
        pivot_bracket_4,
        pivot_rod_1,
    )


def pivot_bracket(name, width=127, depth=20, height=62, pivot_d=20, mount_d=10):
    base_h = 14
    radius = 28.7
    pivot_z = 2.3
    bottom = -height / 2
    shoulder = -17
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, shoulder),
            (radius, shoulder),
            (radius, pivot_z),
            s3d.arc((0, pivot_z), radius, 0, 180),
            (-radius, shoulder),
            (-width / 2, shoulder),
        ]
    )
    part = s3d.extrude(name, profile, depth, both=True)
    part = s3d.at(part, rx=90)
    s3d.hole(part, pivot_d, on=s3d.Frame((0, 0, pivot_z), normal=(0, 1, 0)))
    s3d.hole(part, mount_d, on=s3d.grid(2, 1, 95).move(z=bottom))
    return part


def tapered_locating_pin(name, shaft_d=10, shaft_length=34.34, cone_d=20, cone_length=5.66):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, z=2.83)
    taper = s3d.at(s3d.cone("taper", cone_d, cone_length, d2=shaft_d), z=-20)
    s3d.join(shaft, taper)
    return shaft


def pivot_cap(name, d=179.8, h=66.6, top_d=136):
    radius = d / 2
    half_h = h / 2
    top_r = top_d / 2
    profile = [
        (0, -half_h),
        (top_r, -half_h),
        (top_r + (radius - top_r) * 0.58, -half_h * 0.65),
        (radius, 0),
        (top_r + (radius - top_r) * 0.58, half_h * 0.65),
        (top_r, half_h),
        (0, half_h),
    ]
    return s3d.revolve(name, profile)


def upper_slotted_plate(name, w=790.4, d=622.55, t=15):
    half = w / 2
    outline = s3d.poly(
        [
            (-half * 0.36, -0.50 * d),
            (-half * 0.52, -0.45 * d),
            (-half, 0.28 * d),
            (-half, 0.39 * d),
            (-half * 0.77, 0.48 * d),
            (-half * 0.12, 0.35 * d),
            (0, 0.32 * d),
            (half * 0.12, 0.35 * d),
            (half * 0.77, 0.48 * d),
            (half, 0.39 * d),
            (half, 0.28 * d),
            (half * 0.52, -0.45 * d),
            (half * 0.36, -0.50 * d),
            (half * 0.24, -0.40 * d),
            (0, -0.43 * d),
            (-half * 0.24, -0.40 * d),
        ],
        fillet=30,
    )
    plate = s3d.extrude(name, outline, t, both=True)
    slots = s3d.at(
        s3d.extrude("slot_tool", s3d.slot(w * 0.29, 24), t + 2, both=True), on=s3d.grid(2, 1, w * 0.49).move(y=d * 0.20)
    )
    plate = s3d.cut(plate, slots)
    plate = s3d.hole(plate, 10, on=s3d.grid(2, 4, 100, 140))
    return plate


def lower_slotted_plate(name, w=784.1, d=615.9, t=15, hole_d=10, slot_l=240, slot_w=16):
    outline = s3d.poly(
        [
            (-w / 2, d * 0.36),
            (-w * 0.42, d / 2),
            (-w * 0.06, d * 0.37),
            (0, d * 0.35),
            (w * 0.06, d * 0.37),
            (w * 0.42, d / 2),
            (w / 2, d * 0.36),
            (w / 2, d * 0.25),
            (w * 0.28, -d * 0.39),
            (w * 0.20, -d * 0.49),
            (w * 0.12, -d * 0.40),
            (0, -d * 0.38),
            (-w * 0.12, -d * 0.40),
            (-w * 0.20, -d * 0.49),
            (-w * 0.28, -d * 0.39),
            (-w / 2, d * 0.25),
        ],
        fillet=25,
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(
        plate, hole_d, on=[(-47, 190), (47, 190), (-47, 40), (47, 40), (-47, -25), (47, -25), (-47, -215), (47, -215)]
    )
    left = s3d.at(s3d.extrude("slot tool", s3d.slot(slot_l, slot_w), t + 2, both=True), x=-190, y=130)
    right = s3d.at(s3d.extrude("slot tool", s3d.slot(slot_l, slot_w), t + 2, both=True), x=190, y=130)
    s3d.cut(plate, left, right)
    return plate


def headed_pivot_pin(name, shaft_d=10, shaft_l=40, head_d=35.06):
    shaft_z = -1.57
    head_z = 4.03
    sphere_r = head_d / 2
    shaft_top = shaft_z + shaft_l / 2
    head_top = head_z + sphere_r
    head_h = head_top - shaft_top
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=shaft_z)
    sphere = s3d.at(s3d.sphere(name, head_d), z=head_z - sphere_r)
    clip = s3d.at(s3d.extrude(name, s3d.rect(head_d * 2, head_d * 2), head_h, both=True), z=(head_top + shaft_top) / 2)
    head = s3d.intersect(sphere, clip)
    return s3d.join(shaft, head)


def pivot_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 470.0, both=True), rx=90)
