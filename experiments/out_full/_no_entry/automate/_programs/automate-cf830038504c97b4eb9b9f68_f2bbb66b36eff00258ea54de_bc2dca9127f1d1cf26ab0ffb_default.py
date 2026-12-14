import sand3d as s3d
import math


def three_rod_press():
    part_d = part_d_body()
    sliding_carriage = carriage(part_d, "sliding_carriage", x=-9.91, y=66.63, z=307.93)
    return s3d.assembly("three_rod_press", part_d, sliding_carriage, sliding_carriage=sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-177.8, 64.4))
    return sliding_carriage


def part_d_body():
    guide_rod_1 = s3d.transform(guide_rod("guide_rod_1"), x=-9.91, y=66.63, z=155.53)
    upper_retainer_plate_1 = s3d.transform(
        upper_retainer_plate("upper_retainer_plate"), x=-0.39, y=-0.04, z=307.93, rx=180
    )
    hex_lock_nut_1 = s3d.transform(hex_lock_nut("hex_lock_nut"), x=-9.91, y=-0.04, z=283.98, rx=180)
    press_ram_1 = s3d.transform(press_ram("press_ram"), x=-9.91, y=-0.04, z=102.98, rx=180)
    ram_sleeve_1 = s3d.transform(ram_sleeve("ram_sleeve"), x=-9.91, y=-0.04, z=206.48, rx=180)
    ram_end_cap_1 = s3d.transform(ram_end_cap("ram_end_cap"), x=-9.91, y=-0.04, z=267.48)
    threaded_tie_rod_1 = s3d.transform(threaded_tie_rod("threaded_tie_rod_1"), x=56.76, y=-0.04, z=120.64, ry=90)
    threaded_tie_rod_2 = s3d.transform(threaded_tie_rod("threaded_tie_rod_2"), x=56.76, y=-0.04, z=44.44, ry=90)
    guide_rod_2 = s3d.transform(guide_rod("guide_rod_2"), x=-9.91, y=-66.72, z=155.53)
    thrust_washer_1 = s3d.transform(thrust_washer("thrust_washer"), x=-9.91, y=-0.04, z=260.23, rx=180)
    threaded_tie_rod_3 = s3d.transform(threaded_tie_rod("threaded_tie_rod_3"), x=56.76, y=-0.04, z=273.04, ry=90)
    lower_retainer_plate_1 = s3d.transform(lower_retainer_plate("lower_retainer_plate"), x=-0.39, y=-0.04, z=6.31)
    threaded_tie_rod_4 = s3d.transform(threaded_tie_rod("threaded_tie_rod_4"), x=56.76, y=-0.04, z=196.84, ry=90)
    return s3d.group(
        "part_d_body",
        guide_rod_1,
        upper_retainer_plate_1,
        hex_lock_nut_1,
        press_ram_1,
        ram_sleeve_1,
        ram_end_cap_1,
        threaded_tie_rod_1,
        threaded_tie_rod_2,
        guide_rod_2,
        thrust_washer_1,
        threaded_tie_rod_3,
        lower_retainer_plate_1,
        threaded_tie_rod_4,
    )


def sliding_carriage_body(name):
    sliding_carriage_plate = s3d.transform(
        sliding_carriage_plate_maker(f"{name}_sliding_carriage_plate"), x=9.53, y=-67.61, z=-88.23
    )
    flanged_bushing_1 = s3d.transform(flanged_bushing(f"{name}_flanged_bushing_1"), x=0, y=0, z=-100.23)
    flanged_bushing_2 = s3d.transform(flanged_bushing(f"{name}_flanged_bushing_2"), x=0, y=-133.35, z=-100.23)
    threaded_adjuster_nut_1 = s3d.transform(
        threaded_adjuster_nut(f"{name}_threaded_adjuster_nut"), x=66.53, y=-66.59, z=-100.8, rz=-30
    )
    return s3d.group(name, sliding_carriage_plate, flanged_bushing_1, flanged_bushing_2, threaded_adjuster_nut_1)


def guide_rod(name, diameter=19.05, length=300.99, end_diameter=15.24, pitch=302.89):
    tip_length = (diameter - end_diameter) / 2
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    lower = s3d.at(s3d.extrude("end", s3d.circle(end_diameter), tip_length, taper=-45, both=True), z=-pitch / 2)
    upper = s3d.at(s3d.extrude("end", s3d.circle(end_diameter), tip_length, taper=45, both=True), z=pitch / 2)
    return s3d.join(shaft, lower, upper)


def upper_retainer_plate(name, w=152.4, d=171.45, t=6.35, outer_d=133.35, bore_d=92.08, tab_d=38.1, small_d=19.3):
    cx = -9.52
    plate = s3d.at(s3d.extrude(name, s3d.circle(outer_d), t, both=True), x=cx)
    lugs = [
        s3d.at(s3d.extrude("lug", s3d.circle(tab_d), t, both=True), x=57.15),
        s3d.at(s3d.extrude("lug", s3d.circle(tab_d), t, both=True), x=cx, y=66.67),
        s3d.at(s3d.extrude("lug", s3d.circle(tab_d), t, both=True), x=cx, y=-66.67),
    ]
    s3d.join(plate, lugs)
    s3d.hole(plate, bore_d, on=[(cx, 0)])
    s3d.hole(plate, small_d, depth=t / 2, on=[(cx, 66.67, t / 2), (cx, -66.67, t / 2)])
    hex_tool = s3d.at(s3d.extrude("hex", s3d.polygon(6, 30), t, both=True), x=57.15)
    s3d.cut(plate, hex_tool)
    return plate


def hex_lock_nut(name, across_flats=23.68, height=20, bore_d=20, rim_r=1, angle=39.12):
    body = s3d.extrude(name, s3d.polygon(6, across_flats / math.cos(math.radians(30))), height, both=True)
    body = round_rims(body, rim_r)
    body = s3d.at(body, rz=angle)
    return bore(body, bore_d)


def round_rims(body, radius):
    body = s3d.fillet(body, radius, edges="top")
    return s3d.fillet(body, radius, edges="bottom")


def bore(body, diameter):
    return s3d.hole(body, diameter)


def sliding_carriage_plate_maker(
    name,
    width=152.4,
    depth=127.63,
    thickness=55.75,
    outer_d=133.35,
    bore_d=82.2,
    lower_d=32,
    upper_d=45,
    lug_d=38.1,
    hex_d=27,
):
    cx = -9.52
    cy = 0.94
    plate = s3d.at(s3d.extrude(name, s3d.circle(outer_d), thickness, both=True), x=cx, y=cy)
    lug = s3d.at(s3d.extrude("lug", s3d.circle(lug_d), thickness, both=True), x=57.15, y=cy)
    s3d.join(plate, lug)
    s3d.hole(plate, bore_d, on=(cx, cy))
    s3d.hole(plate, upper_d, on=(cx, 67.61))
    s3d.hole(plate, lower_d, on=(cx, -65.74))
    hex_tool = s3d.at(s3d.extrude("hex_tool", s3d.polygon(6, hex_d), thickness, both=True), x=57.15, y=cy)
    s3d.cut(plate, hex_tool)
    return plate


def press_ram(name, d=106, length=80, top_d=86):
    profile = [
        (0, -length / 2 - (d - top_d) / 2),
        (d / 2, -length / 2 - (d - top_d) / 2),
        (d / 2, length / 2),
        (top_d / 2, length / 2 + (d - top_d) / 2),
        (0, length / 2 + (d - top_d) / 2),
    ]
    return s3d.revolve(name, profile)


def ram_sleeve(name, diameter=87.5, height=107):
    return s3d.extrude(name, s3d.circle(diameter), height, both=True)


def flanged_bushing(name):
    ob = s3d.extrude(name, s3d.circle(22.25), 31.75, both=True)
    s3d.hole(ob, 19.1)
    return s3d.at(ob)


def ram_end_cap(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20), 13, both=True))


def threaded_tie_rod(name, length=75.69, major_d=19.05, minor_d=15.75, pitch=2.4):
    rod = s3d.thread(name, major_d, length, pitch)
    return s3d.at(rod, x=0.03 - length / 2, y=0, z=0, ry=90)


def thrust_washer(name, diameter=65.42, thickness=1.5, edge_radius=1):
    disk = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.fillet(disk, edge_radius, edges="top")
    return disk


def lower_retainer_plate(
    name, w=152.4, d=171.45, t=12.7, ear_d=38.1, bore_d=88.9, small_d=19.3, outer_d=133.35, socket_d=31.75
):
    cx = -9.525
    lug_y = d / 2 - ear_d / 2
    lug_x = w / 2 - ear_d / 2
    plate = s3d.extrude(name, s3d.circle(outer_d), t, both=True)
    s3d.at(plate, x=cx)
    lug1 = s3d.at(s3d.extrude("upper_lug", s3d.circle(ear_d), t, both=True), x=cx, y=lug_y)
    lug2 = s3d.at(s3d.extrude("lower_lug", s3d.circle(ear_d), t, both=True), x=cx, y=-lug_y)
    right = s3d.at(s3d.extrude("right_lug", s3d.circle(ear_d), t, both=True), x=lug_x)
    s3d.join(plate, lug1, lug2, right)
    s3d.hole(plate, bore_d, depth=t + 1, on=(cx, 0))
    s3d.hole(plate, small_d, depth=t + 1, on=[(cx, lug_y), (cx, -lug_y)])
    socket = s3d.extrude("socket", s3d.polygon(6, socket_d), t / 2)
    s3d.cut(plate, s3d.at(socket, x=lug_x))
    return plate


def threaded_adjuster_nut(name, across=29.33, height=57.15, bore=15.75, thread_d=19.05, pitch=2.3):
    body = s3d.extrude(name, s3d.polygon(6, across), height, both=True)
    body = s3d.at(body, rz=90)
    s3d.hole(body, bore, depth=height)
    tool = s3d.at(s3d.thread("thread_tool", thread_d, height, pitch), z=-height / 2)
    body = s3d.cut(body, tool)
    return body
