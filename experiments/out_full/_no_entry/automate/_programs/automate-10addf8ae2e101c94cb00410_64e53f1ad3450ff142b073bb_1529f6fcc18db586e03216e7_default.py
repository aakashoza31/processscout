import sand3d as s3d


def sliding_connector():
    fixed_housing = fixed_housing_body()
    shield_carriage = outer_shield(fixed_housing, "shield_carriage", y=4.92, z=14.95, rx=-90)
    contact_carriage = sliding_carriage(shield_carriage, "contact_carriage", y=-3.7, z=5, rx=90)
    moving_shield = inner_shield(shield_carriage, "moving_shield", y=1.8, z=10, ry=90)
    return s3d.assembly(
        "sliding_connector",
        fixed_housing,
        shield_carriage,
        contact_carriage,
        moving_shield,
        shield_carriage=shield_carriage,
        contact_carriage=contact_carriage,
        moving_shield=moving_shield,
    )


def outer_shield(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shield_carriage = s3d.at(shield_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", shield_carriage, frame, kind="prismatic", range=(-11.8, 0))
    return shield_carriage


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    contact_carriage = s3d.at(contact_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", contact_carriage, frame, kind="prismatic", range=(0, 1.3))
    return contact_carriage


def inner_shield(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_shield = s3d.at(moving_shield_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_shield, frame, kind="prismatic", range=(-8.3, 0))
    return moving_shield


def fixed_housing_body():
    insulator_1 = s3d.transform(insulator("insulator_1"), x=0, y=-5.51, z=17.92, rx=180)
    ground_contact_1 = s3d.transform(ground_contact("ground_contact_1"), x=3.5, y=10.92, z=19.67)
    ground_contact_3 = s3d.transform(ground_contact("ground_contact_3"), x=-3.5, y=10.92, z=19.67)
    connector_housing_piece = s3d.transform(connector_housing("connector_housing"), x=0, y=4.02, z=17.67)
    ground_contact_4 = s3d.transform(ground_contact("ground_contact_4"), x=-3.5, y=-14.73, z=16.92)
    ground_contact_5 = s3d.transform(ground_contact("ground_contact_5"), x=3.5, y=-14.73, z=16.92)
    return s3d.group(
        "fixed_housing",
        insulator_1,
        ground_contact_1,
        ground_contact_3,
        connector_housing_piece,
        ground_contact_4,
        ground_contact_5,
    )


def shield_carriage_body(name):
    piece = s3d.transform(right_shield(f"{name}_piece"), x=-4.16, y=-2.7, z=0.97, rx=180)
    return s3d.group(name, piece)


def contact_carriage_body(name):
    ground_contact_1 = s3d.transform(ground_contact(f"{name}_ground_contact_1"), x=3.5, y=1.25, z=1, rx=90)
    insulator_piece = s3d.transform(insulator(f"{name}_insulator"), x=0, y=2.25, z=-8.23, rx=90)
    ground_contact_2 = s3d.transform(ground_contact(f"{name}_ground_contact_2"), x=-3.5, y=1.25, z=1, rx=90)
    return s3d.group(name, ground_contact_1, insulator_piece, ground_contact_2)


def moving_shield_body(name):
    piece = s3d.transform(left_shield(f"{name}_piece"), x=9.03, y=-4.5, z=4.16, ry=-90, rz=180)
    return s3d.group(name, piece)


def insulator(
    name,
    w=12,
    d=20.85,
    h=4.5,
    wall=0.2,
    recess_length=9,
    terminal_length=2.2,
    terminal_width=0.6,
    terminal_pitch=2,
    outer_pitch=7,
):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d - terminal_length), h, both=True), y=-terminal_length / 2)
    body = opening(body, w - 2 * wall, recess_length, h / 2 - wall, -d / 2, -h / 2 + wall)
    body = terminals(body, terminal_width, terminal_length, wall, terminal_pitch, d / 2 - terminal_length, -wall * 2.5)
    body = terminals(body, terminal_width, wall, wall, outer_pitch, d / 2 - terminal_length, -wall * 2.5)
    return body


def opening(body, width, length, height, start, bottom):
    tool = s3d.at(s3d.extrude("opening", s3d.rect(width, length), height), y=start + length / 2, z=bottom)
    return s3d.cut(body, tool)


def terminals(body, width, length, thickness, pitch, start, height):
    tab = s3d.extrude("terminal", s3d.rect(width, length), thickness, both=True)
    tabs = s3d.at(tab, on=s3d.grid(2, 1, pitch), y=start + length / 2, z=height)
    return s3d.join(body, tabs)


def ground_contact(name):
    return s3d.extrude(name, s3d.rect(0.6, 2.4), 0.2, both=True)


def left_shield(name, w=8.25, d=9.0, h=20.0, t=1.0, short_drop=6.0, step_height=11.0, lip=1.8):
    x = w / 2
    y = d / 2
    z = h / 2
    web = s3d.extrude(name, s3d.poly([(x - t, -z), (x, -z), (x, z), (x - t, z - t)]), d)
    web = s3d.at(web, rx=90, y=y)
    floor = s3d.at(s3d.extrude("floor", s3d.rect(w, d), t), z=-z)
    back = shield_wall("back", w, [(y - t, -z), (y, -z), (y, z), (y - t, z - t)])
    front = shield_wall(
        "short_wall",
        w,
        [
            (-y, -z + short_drop),
            (-y + t / 2, -z + short_drop),
            (-y + t / 2, -z + step_height),
            (-y + lip, -z + step_height),
            (-y + lip, z - t),
            (-y + lip - t, z),
            (-y, z),
        ],
    )
    return s3d.join(web, floor, back, front)


def shield_wall(name, width, outline):
    wall = s3d.extrude(name, s3d.poly(outline), width, both=True)
    return s3d.at(wall, rx=90, rz=90)


def connector_housing(
    name,
    w=15.1,
    d=16.2,
    h=8,
    wall=0.3,
    lip=1,
    back=5,
    tongue_w=11.6,
    tongue_t=1.27,
    tongue_top=2.3,
    floor=-2.72,
    pin_length=2.2,
    pin_width=0.6,
    pin_pitch=2,
):
    end = d / 2 - pin_length
    front = -d / 2
    rear_cavity = end - back
    top = h / 2 - lip
    body = s3d.at(s3d.extrude(name, s3d.rect(w - 2 * lip, end - front), top + h / 2), y=(end + front) / 2, z=-h / 2)
    body = s3d.join(body, mouth_flare(w, lip, front, floor, top))
    body = open_socket(body, w - 2 * lip - 2 * wall, front, rear_cavity, floor + wall, top - wall)
    body = s3d.pocket(
        body,
        s3d.rect(w, rear_cavity - front + 0.5),
        depth=h / 2 + floor,
        on=s3d.Frame((0, (front + rear_cavity + 0.5) / 2, -h / 2), (0, 0, -1)),
    )
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, rear_cavity - front), tongue_t),
        y=(front + rear_cavity) / 2,
        z=tongue_top - tongue_t,
    )
    body = s3d.join(body, tongue)
    tabs = s3d.extrude("contacts", s3d.rect(pin_width, pin_length), wall)
    tabs = s3d.at(tabs, on=s3d.grid(2, 1, pin_pitch), y=end + pin_length / 2, z=tongue_top - tongue_t)
    return s3d.join(body, tabs)


def mouth_flare(width, lip, front, floor, top):
    flare = s3d.extrude("mouth", s3d.rect(width, top - floor + 2 * lip), lip, taper=45)
    return s3d.at(flare, rx=-90, y=front, z=(top + floor) / 2)


def open_socket(body, width, front, back, bottom, top):
    return s3d.pocket(
        body,
        s3d.rect(width, top - bottom),
        depth=back - front,
        on=s3d.Frame((0, front, (top + bottom) / 2), (0, -1, 0)),
    )


def right_shield(name, w=8.25, d=9, h=20, t=1, lip=1.8, step_h=5):
    back = shield_plate(name, t, d, h, x=(-w + t) / 2)
    side = shield_plate("side", w, t, h, y=(d - t) / 2)
    floor = shield_plate("floor", w, d, t, z=(-h + t) / 2)
    upper = shield_plate("upper", w, lip, h / 2 - t, y=(-d + lip) / 2, z=(h / 2 + t) / 2)
    lower = shield_plate("lower", w, t / 2, step_h, y=-d / 2 + t / 4, z=t - step_h / 2)
    return s3d.join(back, side, floor, upper, lower)


def shield_plate(name, width, depth, height, x=0, y=0, z=0):
    plate = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    return s3d.at(plate, x=x, y=y, z=z)
