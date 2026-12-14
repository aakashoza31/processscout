import math
import sand3d as s3d


def rifle_scope():
    scope_assembly = scope_assembly_body()
    focus_knob = focus_dial(scope_assembly, "focus_knob", x=1.24, y=19.05, z=74.59)
    return s3d.assembly("rifle_scope", scope_assembly, focus_knob)


def focus_dial(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    focus_knob = s3d.at(focus_knob_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", focus_knob, frame, kind="continuous")
    return focus_knob


def scope_assembly_body():
    rifle_scope_tube_piece = s3d.transform(
        rifle_scope_tube("scope_assembly_rifle_scope_tube"), x=0.05, y=0, z=38.16, rx=0, ry=0, rz=0
    )
    elevation_dial_cap_piece = s3d.transform(
        rod("scope_assembly_elevation_dial_cap", 19.05, 6.93), x=1.24, y=60.03, z=41.57, rx=0, ry=0, rz=0
    )
    windage_dial_cap_piece = s3d.transform(
        rod("scope_assembly_windage_dial_cap", 19.05, 6.93), x=1.24, y=-23.15, z=41.57, rx=0, ry=0, rz=0
    )
    front_mount_saddle_piece = s3d.transform(
        front_mount_saddle("scope_assembly_front_mount_saddle"), x=-9.98, y=56.52, z=7.23, rx=0, ry=0, rz=0
    )
    rear_mount_saddle_piece = s3d.transform(
        rear_mount_saddle("scope_assembly_rear_mount_saddle"), x=-9.21, y=-19.68, z=6.71, rx=0, ry=0, rz=0
    )
    objective_lens_cap_piece = s3d.transform(
        rod("scope_assembly_objective_lens_cap", 45.72, 6.93), x=1.24, y=143.17, z=41.57, rx=0, ry=0, rz=0
    )
    ocular_lens_cap_piece = s3d.transform(
        rod("scope_assembly_ocular_lens_cap", 45.72, 6.93), x=1.24, y=-136.5, z=41.57, rx=0, ry=0, rz=0
    )
    return s3d.group(
        "scope_assembly",
        rifle_scope_tube_piece,
        elevation_dial_cap_piece,
        windage_dial_cap_piece,
        front_mount_saddle_piece,
        rear_mount_saddle_piece,
        objective_lens_cap_piece,
        ocular_lens_cap_piece,
    )


def focus_knob_body(name):
    focus_knob_piece = s3d.transform(focus_adjustment_knob(f"{name}_piece"), x=0, y=0, z=-6.99, rx=0, ry=0, rz=0)
    return s3d.group(name, focus_knob_piece)


def rifle_scope_tube(
    name,
    length=342.91,
    end_d=50.8,
    tube_d=29.21,
    bore_d=19.05,
    mount_d=38.1,
    mount_width=13.97,
    mount_pitch=76.2,
    axis_x=1.19,
    axis_z=3.4,
    turret_y=19.05,
    knob_d=19.24,
    stem_d=5.08,
    stem_h=15.24,
):
    scope = s3d.at(turned_tube(name, length, end_d, tube_d, bore_d), rx=-90, x=axis_x, z=axis_z)
    frames = s3d.grid(1, 2, 0, mount_pitch, on=s3d.Frame((axis_x, turret_y, axis_z)))
    s3d.join(scope, s3d.at(scope_mount(mount_d, tube_d, mount_width), on=frames))
    stem = s3d.at(
        s3d.cylinder("adjustment stem", stem_d, stem_h), x=axis_x, y=turret_y, z=axis_z + mount_d / 2 - stem_d / 2
    )
    cap = s3d.at(
        s3d.cylinder("stem cap", tube_d / 2, stem_d / 4),
        x=axis_x,
        y=turret_y,
        z=axis_z + mount_d / 2 - stem_d / 2 + stem_h,
    )
    saddle = s3d.at(
        s3d.cylinder("turret saddle", knob_d, stem_d / 2), x=axis_x, y=turret_y, z=axis_z + tube_d / 2 - stem_d / 2
    )
    side = adjustment_drum(knob_d, stem_h, stem_d)
    side = s3d.at(side, ry=-90, x=axis_x - tube_d / 2, y=turret_y, z=axis_z)
    other = s3d.at(adjustment_drum(knob_d, stem_d, stem_d), ry=90, x=axis_x + tube_d / 2, y=turret_y, z=axis_z)
    return s3d.join(scope, stem, cap, saddle, side, other)


def turned_tube(name, length, end_d, tube_d, bore_d):
    r = end_d / 2
    t = tube_d / 2
    b = bore_d / 2
    wall = 2.54
    outline = s3d.poly(
        [
            (r, -length / 2),
            (r, -96),
            s3d.spline([(r, -96), (24, -82), (19, -62), (t, -31)]),
            (t, 50),
            (20.59, 98),
            (r, 125),
            (r, length / 2),
            (r - wall, length / 2),
            (r - wall, 143),
            (20.32, 133),
            (20.32, 99),
            (b, 63),
            (b, -26),
            (20.32, -96),
            (20.32, -133),
            (r - wall, -143),
            (r - wall, -length / 2),
        ]
    )
    return s3d.revolve(name, outline)


def scope_mount(d, tube_d, width):
    ring = s3d.extrude("mount", s3d.circle(d), width, both=True)
    s3d.hole(ring, tube_d)
    ring = s3d.at(ring, rx=90)
    leg = s3d.extrude(
        "mount leg",
        s3d.poly(
            [(d / 2 - 5, -7), (d / 2, -7), (d / 2 - 3, -28), (d / 2 - 3, -40), (d / 2 - 10, -40), (d / 2 - 10, -33)]
        ),
        width,
        both=True,
    )
    leg = s3d.at(leg, rx=90)
    s3d.hole(leg, width / 3, on=s3d.Frame((d / 2 - 6.5, -width / 2, -35), normal=(0, -1, 0)))
    return s3d.join(ring, leg, s3d.transform(s3d.copy(leg), mirror="x"))


def adjustment_drum(d, length, rim):
    drum = s3d.cylinder("drum", d, length)
    lip = s3d.at(s3d.cylinder("drum rim", d + rim / 2, rim), z=length - rim / 2)
    return s3d.join(drum, lip)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def front_mount_saddle(
    name,
    w=7.39,
    length=13.97,
    h=13.36,
    bore_d=5.08,
    back_x=-2.47,
    lip_x=0.62,
    shelf_z=5.73,
    curve_z=2.59,
    bore_z=-1.6,
    corner_r=1,
):
    profile = saddle_section(w, h, back_x, lip_x, shelf_z, curve_z, bore_d, corner_r)
    solid = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    return saddle_bore(solid, bore_d, bore_z)


def saddle_section(w, h, back_x, lip_x, shelf_z, curve_z, radius, corner_r):
    x, z = w / 2, h / 2
    center_x = back_x - radius
    return s3d.poly(
        [
            (-x, z),
            (lip_x, z),
            (lip_x, shelf_z),
            (-2.05, shelf_z),
            (1.92, 3.47),
            (0.77, 1.9),
            (x, -1.64),
            (x, -z + corner_r),
            s3d.arc(center=(x - corner_r, -z + corner_r), r=corner_r, start=0, end=-90),
            (back_x, -z),
            (back_x, curve_z),
            s3d.arc(center=(center_x, curve_z), r=radius, start=0, end=30),
            (-x, z),
        ]
    )


def saddle_bore(solid, diameter, z):
    return s3d.hole(solid, diameter, on=s3d.Frame(origin=(0, 0, z), normal=(1, 0, 0)))


def rear_mount_saddle(
    name,
    width=7.41,
    length=13.97,
    height=13.41,
    bore_d=5.08,
    saddle_d=10.16,
    saddle_x=-7.54,
    saddle_z=2.56,
    heel_r=1,
    top_land=2.65,
    lip_z=5.69,
    lip_tip=0.54,
    lip_root=-1.95,
    tooth_x=1.92,
    tooth_z=3.3,
    valley_x=0.77,
    valley_z=1.7,
    bore_z=-1.63,
):
    left, right = -width / 2, width / 2
    bottom, top = -height / 2, height / 2
    radius = saddle_d / 2
    outline = s3d.poly(
        [
            (left, top),
            (left + top_land, top),
            (lip_tip, lip_z),
            (lip_root, lip_z),
            (tooth_x, tooth_z),
            (valley_x, valley_z),
            (right, bore_z),
            (right, bottom + heel_r),
            s3d.arc(center=(right - heel_r, bottom + heel_r), r=heel_r, start=0, end=-90),
            (saddle_x + radius, bottom),
            (saddle_x + radius, saddle_z),
            s3d.arc(center=(saddle_x, saddle_z), r=radius, start=0, end=20),
            (left, top),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    return cross_bore(body, bore_d, bore_z, right)


def cross_bore(body, diameter, height, right):
    return s3d.hole(body, diameter, on=s3d.Frame((right, 0, height), normal=(1, 0, 0)))


def focus_adjustment_knob(
    name,
    diameter=20.97,
    height=16.52,
    bore_d=6.35,
    shaft_d=19.25,
    shaft_length=5.08,
    band=3.81,
    crown_radius=2.54,
    recess_d=13.46,
    recess_depth=1.28,
    teeth=60,
):
    radius = diameter / 2
    bottom = -height / 2
    crown_base = bottom + 2 * band + shaft_length
    top = height / 2
    shoulder = shaft_d / 2
    rounding_z = top - crown_radius
    outline = s3d.poly(
        [
            (0, bottom),
            (shoulder, bottom),
            (shoulder, crown_base),
            (radius, crown_base),
            (radius, rounding_z),
            s3d.arc(center=(radius - crown_radius, rounding_z), r=crown_radius, start=0, end=90),
            (0, top),
        ]
    )
    knob = s3d.revolve(name, outline)
    knob = grip_teeth(knob, radius, shoulder, bottom, band, teeth)
    knob = grip_teeth(knob, radius, shoulder, bottom + band + shaft_length, band, teeth)
    return s3d.hole(knob, bore_d, on=knob.face("top"), cbore=(recess_d, recess_depth))


def grip_teeth(knob, radius, root, bottom, length, count):
    angle = math.radians(180 / count)
    triangle = s3d.poly(
        [
            (root * math.cos(angle), -root * math.sin(angle)),
            (radius, 0),
            (root * math.cos(angle), root * math.sin(angle)),
        ]
    )
    tool = s3d.extrude("grip tooth", triangle, length)
    return s3d.join(knob, s3d.at(tool, on=s3d.ring(count, 0), z=bottom))
