import sand3d as s3d


def pivoting_pipe_clamp():
    fixed_bracket = fixed_bracket_body()
    left_rail = rail_pair(fixed_bracket, "left_rail", x=-38.19, y=55.98, z=270.26, ry=90)
    right_rail = rail_pair(
        fixed_bracket,
        "right_rail",
        x=60.8,
        y=42.59,
        z=153.67,
        rx=-90,
        rz=90,
        piece_ry=90,
        piece_rz=-90,
        piece_x=-17.41,
        piece_y=50.46,
        piece_z=-1.25,
    )
    moving_bracket = pivot_bracket(left_rail, "moving_bracket", x=-138.06, rz=90)
    jaw_carriage = jaw_slider(moving_bracket, "jaw_carriage", x=-24.91, y=2.5, z=-75, ry=90, rz=180)
    bracket_bushing = bushing_pair(moving_bracket, "bracket_bushing", x=-62.91, y=7.5, z=-45, ry=-90, rz=-90)
    jaw_bushing = bushing_pair(jaw_carriage, "jaw_bushing", x=-30, y=-5, z=4.6, rx=-90, rz=-180)
    return s3d.assembly(
        "pivoting_pipe_clamp",
        fixed_bracket,
        left_rail,
        right_rail,
        moving_bracket,
        jaw_carriage,
        bracket_bushing,
        jaw_bushing,
        fixed_bracket=fixed_bracket,
        left_rail=left_rail,
        right_rail=right_rail,
        moving_bracket=moving_bracket,
        jaw_carriage=jaw_carriage,
        bracket_bushing=bracket_bushing,
        jaw_bushing=jaw_bushing,
    )


def rail_pair(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=-87.61,
    piece_y=-17.41,
    piece_z=1.25,
    piece_ry=-90,
    piece_rz=0,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail = s3d.at(rail_body(name, piece_x, piece_y, piece_z, piece_ry, piece_rz), on=frame)
    s3d.joint(f"{name}_spin", rail, frame, kind="continuous")
    return rail


def pivot_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket = s3d.at(moving_bracket_body(name), on=frame)
    s3d.joint(f"{name}_spin", bracket, frame, kind="continuous")
    return bracket


def jaw_slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    jaw = s3d.at(jaw_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", jaw, frame, kind="prismatic", range=(-12.6, 47.4))
    return jaw


def bushing_pair(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bushing = s3d.at(bushing_body(name), on=frame)
    s3d.joint(f"{name}_spin", bushing, frame, kind="continuous")
    return bushing


def fixed_bracket_body():
    plate = s3d.transform(bracket_plate("bracket_plate_1"), x=-83.19, y=16.07, z=270.26)
    thick = s3d.transform(thick_bracket("thick_bracket"), x=15.8, y=6.25, z=145.79)
    bush = s3d.transform(pivot_bushing("pivot_bushing_1"), x=113.4, y=-46.08, z=388.02, rx=82.16, ry=0.68, rz=129.95)
    return s3d.group("fixed_bracket", plate, thick, bush)


def rail_body(name, x=-87.61, y=-17.41, z=1.25, ry=-90, rz=0):
    piece = s3d.transform(mounting_rail(f"{name}_piece"), x=x, y=y, z=z, ry=ry, rz=rz)
    return s3d.group(name, piece)


def moving_bracket_body(name):
    piece = s3d.transform(bracket_plate(f"{name}_piece"), x=-39.91, z=-45, ry=-90, rz=-90)
    return s3d.group(name, piece)


def jaw_carriage_body(name):
    piece = s3d.transform(sliding_jaw(f"{name}_piece"), x=-30, y=2.5, z=-2.4, rx=-90)
    return s3d.group(name, piece)


def bushing_body(name):
    piece = s3d.transform(pivot_bushing(f"{name}_piece"), z=-7.5)
    return s3d.group(name, piece)


def bracket_plate(
    name,
    width=90,
    depth=90,
    thickness=15,
    bore=24,
    small_bore=5,
    channel_width=60,
    channel_start=-15,
    bore_y=-23,
    rail_width=10,
    drill_depth=7.5,
    drill_y=8.26,
    end_drill_y=39.91,
):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    channel_length = depth / 2 - channel_start
    plate = channel_cut(plate, channel_width, channel_length, channel_start, thickness)
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_width, channel_length), thickness / 3, both=True),
        x=channel_width / 2 - rail_width / 2,
        y=channel_start + channel_length / 2,
    )
    other_rail = s3d.transform(s3d.copy(rail), mirror="x")
    plate = s3d.join(plate, rail, other_rail)
    plate = s3d.hole(plate, bore, on=(0, bore_y))
    plate = radial_drills(plate, width, depth, small_bore, drill_depth, drill_y, end_drill_y)
    return plate


def channel_cut(plate, width, length, start, thickness):
    tool = s3d.at(s3d.extrude("channel", s3d.rect(width, length), thickness * 2, both=True), y=start + length / 2)
    return s3d.cut(plate, tool)


def radial_drills(plate, width, depth, diameter, drill_depth, first_y, second_y):
    plate = s3d.hole(plate, diameter, on=s3d.Frame((width / 2, first_y, 0), normal=(1, 0, 0)), depth=drill_depth)
    plate = s3d.hole(plate, diameter, on=s3d.Frame((width / 2, second_y, 0), normal=(1, 0, 0)), depth=drill_depth)
    return s3d.hole(plate, diameter, on=s3d.Frame((0, -depth / 2, 0), normal=(0, -1, 0)), depth=depth / 2)


def mounting_rail(name, thickness=2.5, width=45, length=206.41, hole_d=5):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, length - 32, width - 16))
    return s3d.at(plate, ry=90)


def thick_bracket(
    name,
    width=90,
    depth=90,
    thickness=35,
    rail_w=15,
    tongue_w=10,
    step=5,
    web_depth=30,
    bore_d=24,
    bore_y=-23,
    pin_d=5,
    pin_pitch=23.33,
    pin_y=24.685,
    pin_z=7.88,
):
    low_h = rail_w
    bottom = -thickness / 2
    web = s3d.at(s3d.extrude(name, s3d.rect(width, web_depth), low_h), y=(web_depth - depth) / 2, z=bottom)
    rail = s3d.at(s3d.extrude("rail", s3d.rect(rail_w, depth), low_h), x=(width - rail_w) / 2, z=bottom)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, depth - web_depth), step),
        x=width / 2 - rail_w - tongue_w / 2,
        y=web_depth / 2,
        z=bottom + step,
    )
    image = s3d.transform(s3d.copy(tongue), mirror="x")
    upright = s3d.at(
        s3d.extrude("upright", s3d.rect(rail_w, depth / 2), thickness), x=(width - rail_w) / 2, y=depth / 4, z=bottom
    )
    s3d.join(web, rail, twin, tongue, image, upright)
    terminal_bore(web, bore_d, bore_y)
    pin_bores(web, pin_d, width / 2, pin_y, pin_z, pin_pitch, rail_w)
    return web


def terminal_bore(ob, diameter, y):
    s3d.hole(ob, diameter, on=s3d.Frame((0, y, 0)))


def pin_bores(ob, diameter, x, y, z, pitch, depth):
    frame = s3d.Frame((x, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=depth)


def pivot_bushing(name, outer_d=24, inner_d=18, length=15, bore_d=5):
    body = s3d.revolve(
        name,
        [(inner_d / 2, -length / 2), (outer_d / 2, -length / 2), (outer_d / 2, length / 2), (inner_d / 2, length / 2)],
    )
    transverse = s3d.Frame((-11, 1.26, 0), normal=(1, 0, 0))
    s3d.hole(body, bore_d, on=transverse, depth=2)
    return body


def sliding_jaw(name, w=60, d=30, h=15, bore=24, cross=5, counter=10, bore_y=-7, groove=10, recess=2):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(body, bore, on=(0, bore_y))
    cross_bore(body, d, cross, counter, recess)
    side_grooves(body, w, d, h, groove)
    return body


def cross_bore(body, depth, diameter, counter, recess):
    face = s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(body, diameter, on=face, cbore=(counter, recess))


def side_grooves(body, width, depth, height, groove):
    tool = s3d.extrude("groove", s3d.rect(groove, depth), height / 3, both=True)
    tool = s3d.at(tool, x=(width - groove) / 2)
    other = s3d.transform(s3d.copy(tool), mirror="x")
    s3d.cut(body, tool, other)
