import math
import sand3d as s3d


def pivoting_linkage():
    pivot_pins = pivot_pins_body()
    bracket = spinning_bracket(pivot_pins, "bracket", x=9.22, y=0.05, z=96.22, rx=-90)
    lever = spinning_lever(pivot_pins, "lever", x=-20.98, z=73.36, rx=-90)
    return s3d.assembly("pivoting_linkage", pivot_pins, bracket, lever)


def spinning_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket = s3d.at(bracket_body(name), on=frame)
    s3d.joint(f"{name}_spin", bracket, frame, kind="continuous")
    return bracket


def spinning_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(name), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def pivot_pins_body():
    pivot_pin_1 = s3d.transform(pivot_pin("pivot_pin_1"), x=9.22, y=0.05, z=96.22)
    pivot_pin_2 = s3d.transform(pivot_pin("pivot_pin_2"), x=-20.98, y=0, z=73.36)
    return s3d.group("pivot_pins", pivot_pin_1, pivot_pin_2)


def bracket_body(name):
    bracket_piece = s3d.transform(pivot_bracket(f"{name}_piece"), x=11.12, y=2.96, z=0, rx=90, rz=-19.49)
    return s3d.group(name, bracket_piece)


def lever_body(name):
    lever_piece = s3d.transform(curved_lever(f"{name}_piece"), x=11.91, y=32.02, z=0, rx=90, rz=7.75)
    return s3d.group(name, lever_piece)


def pivot_bracket(name, width=26, thickness=6.35, height=24, bore_d=3):
    x_left = -width / 2
    x_inner = -8
    x_right_inner = 7
    x_right = width / 2
    z_bottom = -height / 2
    z_top = height / 2
    web_top = -3 + (9 + 7) * 0.29 / 0.96
    profile = s3d.poly(
        [
            (x_left, z_bottom),
            (x_inner, z_bottom),
            (x_inner, -7),
            (-3, -7),
            (web_top, 9),
            (x_right_inner, 9),
            (x_right_inner, 3),
            (x_right, 3),
            (x_right, z_top),
            (x_left, z_top),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(part, bore_d, on=s3d.local(part, -9.5, 6.5, 0))
    return part


def curved_lever(
    name,
    width=45.24,
    thickness=6.35,
    height=77.24,
    stem_x=-4.38,
    shoulder_x=-14.99,
    ledge_z=26.38,
    recess_z=34.38,
    right_top_z=38.38,
    outer_radius=47.72,
    inner_radius=31.185,
    outer_x=32.73,
    bend_z=-8.62,
    inner_x=22.96,
    inner_z=-23.62,
    bore_d=3,
):
    top = height / 2
    bottom = -top
    outer_end = math.degrees(math.atan2(bottom - bend_z, stem_x - outer_x)) + 360
    inner_start = math.degrees(math.atan2(bottom - inner_z, stem_x - inner_x)) + 360
    inner_end = math.degrees(math.atan2(bend_z - inner_z, stem_x - inner_x))
    outline = s3d.poly(
        [
            (-width / 2, ledge_z),
            (shoulder_x, ledge_z - (shoulder_x + width / 2) * 0.625),
            (shoulder_x, bend_z),
            s3d.arc(center=(outer_x, bend_z), r=outer_radius, start=180, end=outer_end),
            (stem_x, bottom),
            s3d.arc(center=(inner_x, inner_z), r=inner_radius, start=inner_start, end=inner_end),
            (stem_x, ledge_z),
            (width / 2, ledge_z),
            (width / 2, right_top_z),
            (15.62, right_top_z),
            (15.62, recess_z),
            (-10.75, recess_z),
            (shoulder_x, top),
            (-width / 2, top),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return pivot_bore(part, (-16.12, 0, 30.12), bore_d)


def pivot_bore(part, position, diameter):
    return s3d.hole(part, diameter, on=s3d.Frame(origin=position, normal=(0, 1, 0)))


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.0), 12.7, both=True), rx=90)
