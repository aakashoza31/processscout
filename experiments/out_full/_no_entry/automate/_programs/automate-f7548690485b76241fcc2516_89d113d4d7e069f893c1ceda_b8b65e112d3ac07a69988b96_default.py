import math
import sand3d as s3d


def rotary_lever_mechanism():
    mechanism_mount = mechanism_mount_body()
    rotating_hub = rotor(mechanism_mount, "rotating_hub", x=0.05, y=-58.63, z=12.02)
    return s3d.assembly("rotary_lever_mechanism", mechanism_mount, rotating_hub)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_hub = s3d.at(rotating_hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_hub, frame, kind="continuous")
    return rotating_hub


def mechanism_mount_body():
    lever_blade_piece = s3d.transform(lever_blade("lever_blade_piece"), x=0.05, y=26.87, z=42.95, rx=0, ry=0, rz=90)
    slotted_wheel_piece = s3d.transform(
        slotted_wheel("slotted_wheel_piece"), x=0.05, y=-48.63, z=16.02, rx=0, ry=0, rz=90
    )
    left_retaining_clip_piece = s3d.transform(
        left_retaining_clip("left_retaining_clip_piece"), x=0.05, y=-58.63, z=40.68, rx=90, ry=0, rz=-45
    )
    rotor_housing_piece = s3d.transform(
        rotor_housing("rotor_housing_piece"), x=0.05, y=-58.63, z=25.52, rx=0, ry=0, rz=0
    )
    right_retaining_clip_piece = s3d.transform(
        right_retaining_clip("right_retaining_clip_piece"), x=0.05, y=-58.63, z=40.78, rx=90, ry=0, rz=45
    )
    return s3d.group(
        "mechanism_mount",
        lever_blade_piece,
        slotted_wheel_piece,
        left_retaining_clip_piece,
        rotor_housing_piece,
        right_retaining_clip_piece,
    )


def rotating_hub_body(name):
    rotating_hub_piece = s3d.transform(four_spoke_rotor(f"{name}_piece"), x=0, y=0, z=-6, rx=0, ry=0, rz=0)
    return s3d.group(name, rotating_hub_piece)


def lever_blade(
    name,
    width=120,
    thickness=5.9,
    height=57.85,
    heel=6,
    web=2,
    upper_r=22.5,
    lower_r=28.63,
    curve_d=400,
):
    bottom = -height / 2
    low = bottom + heel
    high = height / 2 - web
    joint_z = high - upper_r
    joint_x = width / 2 - 21.5 - upper_r
    lower_x = joint_x - lower_r
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, high),
            (joint_x + upper_r, high),
            s3d.arc(center=(joint_x + upper_r, joint_z), r=upper_r, start=90, end=180),
            s3d.arc(center=(lower_x, joint_z), r=lower_r, start=0, end=-90),
            (-width / 2, joint_z - lower_r),
        ]
    )
    blade = s3d.at(s3d.extrude(name, profile, web, both=True), rx=90, y=(thickness - web) / 2)
    base = s3d.at(s3d.extrude("heel", s3d.rect(width, thickness), heel), z=bottom)
    base = curve_heel(base, curve_d, -3.11, -198.93)
    return s3d.join(blade, base)


def curve_heel(ob, diameter, x, y):
    return s3d.hole(ob, diameter, on=(x, y))


def slotted_wheel(
    name,
    w=65,
    d=45,
    t=8,
    bore_d=15.1,
    counter_d=35.2,
    slot_w=6,
    bore_x=-10,
    slot_start=15.5,
    recess_depth=3,
    web=2,
):
    r = d / 2
    nose = w / 2
    outline = s3d.poly(
        [
            (bore_x, -r),
            s3d.spline(
                [
                    (bore_x, -r),
                    (bore_x + (nose - bore_x) * 0.707, -r * 0.707),
                    (nose, 0),
                    (bore_x + (nose - bore_x) * 0.707, r * 0.707),
                    (bore_x, r),
                ],
                tangents=((1, 0), (-1, 0)),
            ),
            s3d.arc(center=(bore_x, 0), r=r, start=90, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = counterbore(plate, bore_d, counter_d, recess_depth, bore_x)
    return nose_slot(plate, nose, slot_start, slot_w, t - web)


def counterbore(ob, d, counter_d, depth, x):
    return s3d.hole(ob, d, on=ob.face("top").move(x=x), cbore=(counter_d, depth))


def nose_slot(ob, nose, start, width, depth):
    return s3d.pocket(ob, s3d.rect(2 * (nose - start), width), depth=depth, on=ob.face("top").move(x=nose))


def four_spoke_rotor(
    name,
    span=56.59,
    height=12,
    blade_w=15,
    blade_h=5,
    shaft_d=6,
    shaft_l=4.5,
    hub_d=8.5,
    hub_l=2.51,
    tip_chamfer=0.5,
):
    half_l = (span * math.sqrt(2) - blade_w) / 2
    half_w = blade_w / 2
    base_z = -height / 2
    shaft_z = height / 2 - shaft_l - tip_chamfer
    outline = s3d.poly(
        [
            (-half_w, -half_l),
            (half_w, -half_l),
            (half_w, -half_w),
            (half_l, -half_w),
            (half_l, half_w),
            (half_w, half_w),
            (half_w, half_l),
            (-half_w, half_l),
            (-half_w, half_w),
            (-half_l, half_w),
            (-half_l, -half_w),
            (-half_w, -half_w),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, blade_h, taper=45), z=base_z, rz=45)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_l), z=shaft_z - hub_l)
    shaft = shaft_tip(shaft_d, shaft_l + tip_chamfer, tip_chamfer)
    shaft = s3d.at(shaft, z=shaft_z)
    return s3d.join(body, hub, shaft)


def shaft_tip(d, length, bevel):
    shaft = s3d.cylinder("shaft", d, length)
    return s3d.chamfer(shaft, bevel, edges="top", angle=45)


def left_retaining_clip(name, width=35, length=47.31, thickness=5):
    radius = width / 2
    inner_radius = radius - 2.5
    center_y = 6.34
    leg_bottom = -23.66
    outer_radius = length / 2 - center_y
    clip = s3d.at(s3d.extrude(name, s3d.circle(width), thickness, both=True), y=center_y)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(inner_radius * 2), thickness + 2, both=True), y=center_y)
    s3d.cut(clip, bore)
    lower = s3d.at(
        s3d.box("lower_opening", width + 2, radius + 1, thickness + 2),
        y=center_y - (radius + 1) / 2,
        z=-(thickness + 2) / 2,
    )
    s3d.cut(clip, lower)
    leg_width = radius - inner_radius
    overlap = 5
    leg_length = center_y - leg_bottom + overlap
    legs = s3d.at(
        s3d.box("legs", leg_width, leg_length, thickness),
        x=radius - leg_width / 2,
        y=(center_y + leg_bottom + overlap) / 2,
        z=-thickness / 2,
    )
    other_leg = s3d.transform(s3d.copy(legs), mirror="x")
    s3d.join(clip, legs, other_leg)
    notch = s3d.at(
        s3d.box("crown_notch", 5.1, 1.5, thickness + 2),
        y=center_y + outer_radius - 0.5,
        z=-(thickness + 2) / 2,
    )
    s3d.cut(clip, notch)
    return clip


def rotor_housing(
    name,
    diameter=35,
    height=17,
    flange_t=3,
    wall=2,
    outer_width=24.1,
    depth=13,
    notch_d=9,
    slot_d=4,
    slot_pitch=6,
    slot_x=8.05,
    lip=1.5,
):
    base_z = -height / 2 + flange_t
    top_z = height / 2
    ob = s3d.at(s3d.extrude(name, s3d.circle(diameter), flange_t), z=-height / 2)
    side = s3d.at(
        s3d.extrude("side", s3d.rect(wall, depth), height - flange_t),
        x=(outer_width - wall) / 2,
        z=base_z,
    )
    other = s3d.transform(s3d.copy(side), mirror="x")
    front = s3d.at(
        s3d.extrude("front", s3d.rect(outer_width, wall), height - flange_t),
        y=-(depth - wall) / 2,
        z=base_z,
    )
    front = open_bearing(front, notch_d, flange_t / 2, depth, top_z)
    rear = s3d.at(
        s3d.extrude("rear_ledge", s3d.rect(outer_width / 2 + slot_pitch, wall), flange_t + wall / 4),
        x=-outer_width / 4 + slot_pitch / 2,
        y=(depth - wall) / 2,
        z=base_z,
    )
    lip_ob = s3d.at(
        s3d.extrude("lip", s3d.rect(lip, wall), height - flange_t),
        x=-outer_width / 2 + wall + lip / 2,
        y=(depth - wall) / 2,
        z=base_z,
    )
    ob = s3d.join(ob, side, other, front, rear, lip_ob)
    ob = edge_slots(ob, diameter, flange_t, slot_d, slot_pitch, slot_x, -height / 2)
    return ob


def open_bearing(ob, diameter, center_z, depth, top_z):
    frame = s3d.Frame((0, -depth / 2, center_z), (0, -1, 0))
    ob = s3d.hole(ob, diameter, on=frame)
    tool = s3d.at(s3d.extrude("opening", s3d.rect(diameter, depth), top_z - center_z), z=center_z)
    return s3d.cut(ob, tool)


def edge_slots(ob, diameter, thickness, slot_d, pitch, x, bottom):
    tool = s3d.at(
        s3d.extrude("radial_slot", s3d.rect(slot_d, slot_d), thickness),
        on=s3d.ring(4, diameter / 2 - slot_d / 4, start=45),
        z=bottom,
    )
    ob = s3d.cut(ob, tool)
    frame = s3d.Frame((x, pitch + pitch / 4, bottom + thickness)).turn(rz=90)
    return s3d.pocket(ob, s3d.slot(pitch + slot_d, slot_d), depth=thickness, on=frame)


def right_retaining_clip(name, width=35, length=47.5, thickness=5):
    outer_radius = width / 2
    band = outer_radius - 15
    center_y = length / 2 - outer_radius
    inner_radius = outer_radius - band
    arc_path = s3d.arc(center=(0, center_y), r=(outer_radius + inner_radius) / 2, start=0, end=180)
    curved = s3d.extrude("curved_band", s3d.stroke(arc_path, band), thickness, both=True)
    leg_length = length - outer_radius
    leg_y = center_y - leg_length / 2
    leg_x = inner_radius + band / 2
    legs = s3d.at(s3d.extrude("legs", s3d.rect(band, leg_length), thickness, both=True), y=leg_y)
    legs = s3d.at(legs, x=leg_x)
    other = s3d.transform(s3d.copy(legs), mirror="x")
    s3d.join(curved, legs, other)
    return curved
