import math
import sand3d as s3d


def elbow_pipe_fixture():
    fixed_support = fixed_support_body()
    sliding_rotating_cup = cup(
        fixed_support, "sliding_rotating_cup", x=-65.84, y=-57.98, z=74.98, rx=-90, ry=-1.83, rz=90
    )
    return s3d.assembly("elbow_pipe_fixture", fixed_support, sliding_rotating_cup)


def cup(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rotating_cup = s3d.at(sliding_rotating_cup_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_rotating_cup, frame, kind="prismatic", range=(-171.1, 39.4))
    s3d.joint(f"{name}_spin", sliding_rotating_cup, frame, kind="continuous")
    return sliding_rotating_cup


def fixed_support_body():
    mounting_block_piece = s3d.transform(
        mounting_block("mounting_block_piece"), x=-90.44, y=-59.25, z=276.86, rx=90, rz=90
    )
    twin_plate_link_1 = s3d.transform(twin_plate_link("twin_plate_link_1_piece"), x=-59.81, y=-57.98, z=74.98, ry=90)
    split_cylindrical_collar_piece = s3d.transform(
        split_cylindrical_collar("split_cylindrical_collar_piece"), x=-67.6, y=10.3, z=38.12, rx=180, rz=90
    )
    twin_plate_link_2 = s3d.transform(twin_plate_link("twin_plate_link_2_piece"), x=-59.81, y=71.51, z=74.98, ry=90)
    sliding_cup_1 = s3d.transform(
        sliding_cup("sliding_cup_1_piece"), x=-66.33, y=71.51, z=74.98, rx=90, ry=40.95, rz=-90
    )
    curved_pipe_shroud_piece = s3d.transform(
        curved_pipe_shroud("curved_pipe_shroud_piece"), x=36.81, y=10.3, z=241.81, ry=-45, rz=180
    )
    pin_mount_block_1 = s3d.transform(pin_mount_block("pin_mount_block_1_piece"), x=34.33, y=71.51, z=74.98, rz=90)
    pin_mount_block_2 = s3d.transform(pin_mount_block("pin_mount_block_2_piece"), x=34.33, y=-57.98, z=74.98, rz=90)
    elbow_pipe_fitting_piece = s3d.transform(elbow_pipe_fitting("elbow_pipe_fitting_piece"), x=-44.95, y=10.3, z=143.35)
    return s3d.group(
        "fixed_support",
        mounting_block_piece,
        twin_plate_link_1,
        split_cylindrical_collar_piece,
        twin_plate_link_2,
        sliding_cup_1,
        curved_pipe_shroud_piece,
        pin_mount_block_1,
        pin_mount_block_2,
        elbow_pipe_fitting_piece,
    )


def sliding_rotating_cup_body(name):
    piece = s3d.transform(sliding_cup(f"{name}_piece"))
    return s3d.group(name, piece)


def mounting_block(name):
    return s3d.extrude(name, s3d.rect(149.86, 93.98), 63.5, both=True)


def twin_plate_link(name, w=50.8, d=50.8, h=124.76, shaft_d=9.53):
    plate_t = h / 2 - w
    lower = s3d.at(s3d.box(name, w, d, plate_t), z=-h / 2)
    upper = s3d.transform(s3d.copy(lower), mirror="z")
    upper = s3d.transform(upper, z=-w / 2)
    rod = s3d.extrude("shaft", s3d.circle(shaft_d), h, both=True)
    return s3d.join(lower, upper, rod)


def split_cylindrical_collar(name, outer_d=88.9, inner_d=77.27, length=76.2, opening_width=50.8):
    collar = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(collar, inner_d)
    lower_openings(collar, outer_d, opening_width, length / 2)
    return collar


def lower_openings(collar, span, width, depth):
    return s3d.pocket(collar, s3d.rect(span, width), depth=depth, on=collar.face("bottom"))


def sliding_cup(name, d=88.9, h=48.26, pocket_d=77.27, bore_d=9.53, pocket_depth=18.34):
    cup = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(cup, pocket_d, depth=pocket_depth, on=s3d.local(cup, z=h / 2))
    s3d.hole(cup, pocket_d, depth=pocket_depth, on=s3d.local(cup, z=-h / 2).turn(rx=180))
    s3d.hole(cup, bore_d, depth=h, on=s3d.local(cup, z=h / 2))
    return cup


def curved_pipe_shroud(name, diameter=88.9, bore=77.27, length=172.97, ridge_offset=25.4):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(body, bore)
    return miter_roof(body, length / 2, ridge_offset)


def miter_roof(body, height, offset):
    ridge = (offset, 0, height)
    body = s3d.split(body, s3d.Frame(ridge, normal=(-1, 0, 1)), keep="below")
    body = s3d.split(body, s3d.Frame(ridge, normal=(1, 0, 1)), keep="below")
    return body


def pin_mount_block(name, w=50.8, overall_d=63.5, h=50.8, pin_d=12.7, pin_l=12.7, bore_d=2.54):
    d = overall_d - pin_l
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    block = s3d.at(block, y=-pin_l / 2)
    pin = s3d.extrude("pin", s3d.circle(pin_d), pin_l, both=True)
    pin = s3d.at(pin, y=overall_d / 2 - pin_l / 2, rx=-90)
    s3d.join(block, pin)
    bore_frame = s3d.Frame((0, overall_d / 2, 0), normal=(0, 1, 0))
    s3d.hole(block, bore_d, depth=pin_l, on=bore_frame)
    return block


def elbow_pipe_fitting(
    name,
    d=106,
    bore=70.31,
    socket_d=84.93,
    radius=53.53,
    length=73,
    socket_depth=34,
    edge=1.81,
    bevel=1.475,
    base_x=-22.65,
    base_z=-101.125,
):
    tangent_z = base_z + length
    center_x = base_x + radius
    q = math.sqrt(0.5)
    end_x = center_x - radius * q
    end_z = tangent_z + radius * q
    lower = s3d.at(s3d.extrude(name, s3d.circle(d), length + edge), x=base_x, z=base_z)
    upper = s3d.at(s3d.extrude("upper", s3d.circle(d), length + edge), x=end_x - edge * q, z=end_z - edge * q, ry=45)
    bend = curved_solid("bend", d, radius, center_x, tangent_z)
    body = s3d.join(lower, upper, bend)
    passage = curved_solid("curved passage", bore, radius, center_x, tangent_z)
    body = s3d.cut(body, passage)
    bottom = s3d.Frame((base_x, 0, base_z), (0, 0, -1))
    top = s3d.Frame((end_x + length * q, 0, end_z + length * q), (q, 0, q))
    body = socket_bore(body, bottom, bore, socket_d, length + edge, socket_depth, bevel)
    body = socket_bore(body, top, bore, socket_d, length + edge, socket_depth, bevel)
    return body


def curved_solid(name, d, radius, x, z):
    path = s3d.arc(center=(x, z), r=radius, start=135, end=180)
    return s3d.at(s3d.wire(name, path, d), rx=90)


def socket_bore(body, frame, bore, socket_d, length, depth, bevel):
    return s3d.hole(body, bore, on=frame, depth=length, cbore=(socket_d, depth), csk=(socket_d + 2 * bevel, 90))
