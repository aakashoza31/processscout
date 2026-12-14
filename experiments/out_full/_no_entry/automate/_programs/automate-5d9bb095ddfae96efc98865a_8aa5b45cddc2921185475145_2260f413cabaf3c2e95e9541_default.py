import math
import sand3d as s3d


def fidget_spinner():
    spinner_base = spinner_base_body()
    upper_button = button(spinner_base, "upper_button", y=-7.3, z=12.2, rx=180)
    lower_button = button(spinner_base, "lower_button", y=-7.3, z=2.2)
    return s3d.assembly("fidget_spinner", spinner_base, upper_button, lower_button)


def button(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(button_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 6.2))
    return body


def spinner_base_body():
    bearing_piece = s3d.transform(bearing("spinner_base_bearing"), x=0, y=-7.3, z=7.2, rx=0, ry=0, rz=0)
    part_b_piece = s3d.transform(part_b("spinner_base_part_b"), x=0, y=-0.05, z=7.2, rx=0, ry=0, rz=0)
    return s3d.group("spinner_base", bearing_piece, part_b_piece)


def button_body(name):
    piece = s3d.transform(spinner_button(f"{name}_piece"), x=0, y=0, z=0.8, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def bearing(name):
    ob = s3d.extrude(name, s3d.circle(32.0), 10.0, both=True)
    s3d.hole(ob, 12.0)
    return s3d.at(ob)


def part_b(name, thickness=8, pitch_r=29, lobe_d=22, waist_d=70, waist_r=53, bore_d=32, hex_d=19.6, center_y=-7.25):
    blank = s3d.extrude(name, s3d.offset(s3d.polygon(3, 2 * pitch_r), lobe_d / 2), thickness, both=True)
    blank = s3d.at(blank, rz=90, y=center_y)
    origin = s3d.Frame((0, center_y, 0))
    waist = s3d.ring(3, waist_r, start=30, on=origin)
    s3d.hole(blank, waist_d, on=waist)
    center_bore(blank, bore_d, origin)
    hex_holes(blank, hex_d, pitch_r, thickness, origin)
    return blank


def center_bore(ob, d, origin):
    s3d.hole(ob, d, on=origin)


def hex_holes(ob, d, radius, thickness, origin):
    tool = s3d.extrude("hexagon", s3d.polygon(6, d), thickness * 2, both=True)
    s3d.cut(ob, s3d.at(tool, on=s3d.ring(3, radius, start=90, on=origin)))


def spinner_button(
    name,
    diameter=35,
    thickness=3,
    hub_d=12,
    hub_top=3,
    recess_d=32.5,
    recess_depth=1,
    land_d=19,
    land_h=0.2,
    rim_r=0.5,
    bevel_angle=20,
):
    plate = s3d.at(s3d.cylinder(name, diameter, thickness), z=-thickness)
    s3d.fillet(plate, rim_r, edges="bottom")
    recess(plate, recess_d, recess_depth)
    land = s3d.at(s3d.cylinder("land", land_d, land_h), z=-recess_depth)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_top - recess_depth + recess_depth - land_h), z=-recess_depth + land_h)
    cap = s3d.at(
        s3d.cone("cap", hub_d, recess_depth, d2=hub_d - 2 * recess_depth * math.tan(math.radians(bevel_angle))),
        z=hub_top - recess_depth,
    )
    return s3d.join(plate, land, hub, cap)


def recess(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=ob.face("top"), depth=depth)
