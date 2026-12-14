import math
import sand3d as s3d


def garden_cart():
    cart_chassis = cart_chassis_body()
    small_wheel_carriage = carriage(cart_chassis, "small_wheel_carriage", x=315.99, y=-27.27, z=179.29, rx=90)
    large_wheel_hub_carriage = hub_carriage(
        cart_chassis, "large_wheel_hub_carriage", x=85.51, y=-27.27, z=229.29, rx=-90
    )
    opposite_hub_carriage = hub_carriage(
        cart_chassis, "opposite_hub_carriage", x=85.51, y=109.26, z=229.29, rx=90, ry=-22.52
    )
    wheel_axle_carriage = axle(cart_chassis, "wheel_axle_carriage", x=85.51, y=-27.27, z=229.29, rx=90)
    other_wheel_hub_carriage = hub_carriage(
        cart_chassis, "other_wheel_hub_carriage", x=315.99, y=104.49, z=179.29, rx=90, piece_rz=-0.92
    )
    small_wheel_axle_carriage = axle(small_wheel_carriage, "small_wheel_axle_carriage", rz=179.08)
    large_wheel_carriage = large_wheel(large_wheel_hub_carriage, "large_wheel_carriage", rx=180, rz=180)
    other_large_wheel_carriage = large_wheel(
        wheel_axle_carriage, "other_large_wheel_carriage", z=-152.4, rx=180, rz=132.03
    )
    other_small_wheel_carriage = spinning_carriage(
        small_wheel_axle_carriage, "other_small_wheel_carriage", z=-152.4, rx=-180, rz=-180
    )
    return s3d.assembly(
        "garden_cart",
        cart_chassis,
        small_wheel_carriage,
        large_wheel_hub_carriage,
        opposite_hub_carriage,
        wheel_axle_carriage,
        other_wheel_hub_carriage,
        small_wheel_axle_carriage,
        large_wheel_carriage,
        other_large_wheel_carriage,
        other_small_wheel_carriage,
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(small_wheel_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def hub_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(hub_carriage_body(name, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(wheel_axle_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def large_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(large_wheel_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(other_small_wheel_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def cart_chassis_body():
    axle_rod_1 = s3d.transform(axle_rod("axle_rod_1"), x=325.51, y=41.9, z=231.67)
    side_frame_rail_1 = s3d.transform(side_frame_rail("side_frame_rail_1"), x=208.69, y=-24.89, z=204.29)
    side_frame_rail_2 = s3d.transform(side_frame_rail("side_frame_rail_2"), x=208.69, y=106.88, z=204.29)
    cart_bed_1 = s3d.transform(cart_bed("cart_bed_1"), x=246.14, y=10.99, z=232.94, rz=90)
    slotted_deck_1 = s3d.transform(slotted_deck("slotted_deck_1"), x=-298.51, y=-56.9, z=2.38)
    cart_bed_2 = s3d.transform(cart_bed("cart_bed_2"), x=246.14, y=70.99, z=232.94, rz=90)
    axle_rod_4 = s3d.transform(axle_rod("axle_rod_4"), x=103.29, y=48.93, z=229.29, rx=90)
    slotted_deck_2 = s3d.transform(slotted_deck("slotted_deck_2"), x=246.14, y=40.99, z=229.29, rz=90)
    curved_handle_piece = s3d.transform(curved_handle("curved_handle"), x=331.86, y=41.9, z=229.29, rx=180, rz=-90)
    return s3d.group(
        "cart_chassis",
        axle_rod_1,
        side_frame_rail_1,
        side_frame_rail_2,
        cart_bed_1,
        slotted_deck_1,
        cart_bed_2,
        axle_rod_4,
        slotted_deck_2,
        curved_handle_piece,
    )


def small_wheel_carriage_body(name):
    wheel_hub_piece = s3d.transform(wheel_hub(f"{name}_wheel_hub"), z=-3.56, rz=-0.92)
    small_spoked_wheel_piece = s3d.transform(small_spoked_wheel(f"{name}_small_spoked_wheel"), z=0.79, rx=90, rz=-0.92)
    return s3d.group(name, wheel_hub_piece, small_spoked_wheel_piece)


def hub_carriage_body(name, rz=0):
    piece = s3d.transform(wheel_hub(f"{name}_piece"), z=3.56, rz=rz)
    return s3d.group(name, piece)


def wheel_axle_carriage_body(name):
    piece = s3d.transform(axle_rod(f"{name}_piece"), z=-76.2)
    return s3d.group(name, piece)


def large_wheel_carriage_body(name):
    piece = s3d.transform(large_spoked_wheel(f"{name}_piece"), z=0.79, rx=90)
    return s3d.group(name, piece)


def other_small_wheel_carriage_body(name):
    piece = s3d.transform(small_spoked_wheel(f"{name}_piece"), z=-0.79, rx=90)
    return s3d.group(name, piece)


def wheel_hub(name):
    ob = s3d.extrude(name, s3d.circle(18.54), 7.11, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob)


def axle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 152.4, both=True))


def side_frame_rail(
    name,
    length=278.11,
    thick=4.76,
    height=81.75,
    eye_d=31.75,
    bore_d=18.54,
    rail_w=12.7,
    slot_d=6.35,
    pitch=15.87,
    rail_z=25,
    left_x=-123.18,
    leg_x=107.3,
    window_w=42.86,
    window_pitch=84.9,
):
    end_x = length / 2 - rail_w / 2
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(end_x - left_x, rail_w), thick, both=True), x=(end_x + left_x) / 2, y=rail_z
    )
    cap = s3d.at(s3d.extrude("cap", s3d.circle(rail_w), thick, both=True), x=end_x, y=rail_z)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), thick, both=True), x=left_x, y=rail_z)
    leg = s3d.at(s3d.extrude("leg", s3d.rect(rail_w, 2 * rail_z), thick, both=True), x=leg_x)
    lower = s3d.at(s3d.extrude("lower_eye", s3d.circle(eye_d), thick, both=True), x=leg_x, y=-height / 2 + eye_d / 2)
    rail = s3d.join(rail, cap, eye, leg, lower)
    rail = eye_bores(rail, bore_d, left_x, leg_x, rail_z)
    rail = rail_openings(rail, slot_d, pitch, rail_z, left_x, leg_x, thick, end_x, window_w, window_pitch)
    return s3d.transform(rail, rx=90)


def eye_bores(ob, d, left_x, leg_x, z):
    s3d.hole(ob, d, on=(left_x, z))
    return s3d.hole(ob, d, on=(leg_x, -z))


def rail_openings(ob, d, pitch, z, left_x, leg_x, t, end_x, window_w, window_pitch):
    s3d.hole(ob, d, on=(left_x + 17.78, z))
    frames = s3d.grid(2, 1, 2 * pitch).move(x=left_x + 57.455, y=z, z=t / 2)
    s3d.pocket(ob, s3d.slot(pitch + d, d), on=frames)
    frames = s3d.grid(2, 1, window_pitch).move(x=36.89, y=z, z=t / 2)
    s3d.pocket(ob, s3d.rect(window_w, t), on=frames)
    s3d.pocket(ob, s3d.rect(d, t), on=s3d.Frame((end_x, z, t / 2)))
    return s3d.pocket(ob, s3d.slot(15.08 + d, d), on=s3d.Frame((leg_x, 7.94, t / 2)).turn(rz=90))


def cart_bed(name):
    return s3d.extrude(name, s3d.rect(60.0, 120.0), 2.54, both=True)


def slotted_deck(name, w=136.53, d=139.7, t=4.76, hole_d=6.35, pitch=54.81):
    shoulder = d / 2 - hole_d
    notch = shoulder / 3
    hx = w / 2
    hy = d / 2
    p = s3d.poly(
        [
            (-hx, -shoulder),
            (-shoulder, -shoulder),
            (-shoulder, -hy),
            (-shoulder + hole_d, -shoulder),
            (shoulder - hole_d, -shoulder),
            (shoulder, -hy),
            (shoulder, -shoulder),
            (hx, -shoulder),
            (hx, -notch),
            (shoulder, -notch),
            (shoulder, notch),
            (hx, notch),
            (hx, shoulder),
            (shoulder, shoulder),
            (shoulder, hy),
            (shoulder - hole_d, shoulder),
            (-shoulder + hole_d, shoulder),
            (-shoulder, hy),
            (-shoulder, shoulder),
            (-hx, shoulder),
            (-hx, notch),
            (-shoulder, notch),
            (-shoulder, -notch),
            (-hx, -notch),
        ]
    )
    plate = s3d.extrude(name, p, t, both=True)
    mounting_holes(plate, hole_d, pitch)
    diagonal_slots(plate, hole_d, shoulder, t)
    return plate


def mounting_holes(plate, diameter, radius):
    offset = diameter * 1.5
    reach = math.sqrt(radius**2 - offset**2)
    angle = math.degrees(math.atan2(offset, reach))
    s3d.hole(plate, diameter, on=s3d.ring(4, radius, start=angle))
    s3d.hole(plate, diameter, on=s3d.ring(4, radius, start=-angle))


def diagonal_slots(plate, diameter, shoulder, t):
    inner = diameter * 1.5
    outer = shoulder - inner
    center = (inner + outer) / 2
    step = (outer - inner) / 3
    for level in range(3):
        length = (outer - inner - level * step) * math.sqrt(2) + diameter
        tool = s3d.extrude("diagonal_slot", s3d.slot(length, diameter), t * 2, both=True)
        frames = s3d.ring(4, center * math.sqrt(2), start=45)
        if level:
            tools = s3d.at(tool, on=frames, y=level * step / math.sqrt(2))
            s3d.cut(plate, tools)
            tool = s3d.extrude("diagonal_slot", s3d.slot(length, diameter), t * 2, both=True)
            tools = s3d.at(tool, on=frames, y=-level * step / math.sqrt(2))
        else:
            tools = s3d.at(tool, on=frames)
        s3d.cut(plate, tools)


def large_spoked_wheel(name, diameter=140, thickness=1.59, opening_d=127.3, bore_d=6.1):
    rim = s3d.at(s3d.extrude("rim", s3d.circle(diameter), thickness, both=True), rx=90)
    aperture = s3d.at(s3d.extrude("aperture", s3d.circle(opening_d), thickness * 2, both=True), rx=90)
    wheel = s3d.cut(rim, aperture)
    hub_d = diameter * 0.115
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True), rx=90)
    width = thickness * 6
    length = (opening_d - hub_d) / 2
    spoke = s3d.extrude("spoke", s3d.rect(width, thickness), length, both=True)
    spoke = s3d.at(spoke, z=(opening_d + hub_d) / 4)
    second = s3d.transform(s3d.copy(spoke), ry=120)
    third = s3d.transform(s3d.copy(spoke), ry=240)
    s3d.join(wheel, hub, spoke, second, third)
    s3d.hole(wheel, bore_d, depth=thickness)
    return wheel


def small_spoked_wheel(name, d=100, t=1.59, bore_d=6.1, hub_d=12.45, inner_d=93.65, spoke_w=3.2):
    rim = s3d.extrude("rim", s3d.circle(d), t, both=True)
    s3d.hole(rim, inner_d)
    spoke_len = (inner_d - hub_d) / 2
    spoke = s3d.extrude("spoke", s3d.rect(spoke_w, spoke_len), t, both=True)
    spoke = s3d.at(spoke, y=hub_d / 2 + spoke_len / 2)
    spoke_b = s3d.transform(s3d.copy(spoke), rz=120)
    spoke_c = s3d.transform(s3d.copy(spoke), rz=240)
    hub = s3d.extrude("hub", s3d.circle(hub_d), t, both=True)
    wheel = s3d.join(rim, spoke, spoke_b, spoke_c, hub)
    s3d.hole(wheel, bore_d)
    return s3d.at(wheel, rx=90)


def curved_handle(name, length=138.33, width=25.4, thickness=4.76, bore_d=6.35):
    neck = length / 2 - thickness
    band_width = width / 2
    rise = width / 2
    outline = handle_outline(neck, rise, band_width)
    band = s3d.extrude(name, outline, thickness, both=True)
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(thickness, bore_d), thickness, both=True), x=length / 2 - thickness / 2, y=-bore_d
    )
    band = s3d.join(band, tab, s3d.transform(s3d.copy(tab), mirror="x"))
    return s3d.hole(band, bore_d, on=(0, bore_d))


def handle_outline(neck, rise, band_width):
    upper = s3d.spline([(-neck, 0), (-neck / 2, rise * 0.7), (0, rise), (neck / 2, rise * 0.7), (neck, 0)])
    lower = s3d.spline(
        [
            (neck, -band_width),
            (neck / 2, rise * 0.7 - band_width),
            (0, rise - band_width),
            (-neck / 2, rise * 0.7 - band_width),
            (-neck, -band_width),
        ]
    )
    return s3d.poly([(-neck, 0), upper, (neck, -band_width), lower])
