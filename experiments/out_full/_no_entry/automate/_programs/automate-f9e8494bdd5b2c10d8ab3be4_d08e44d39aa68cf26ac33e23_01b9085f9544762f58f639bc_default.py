import sand3d as s3d


def vertical_drive_enclosure():
    mechanism_chassis = mechanism_chassis_body()
    bushing_carriage = bushing_carrier(mechanism_chassis, "bushing_carriage", x=189.98, y=-47.55, z=71.02, rx=180)
    clamp_carriage = clamp_carrier(mechanism_chassis, "clamp_carriage", x=189.98, y=-47.55, z=61.02)
    return s3d.assembly("vertical_drive_enclosure", mechanism_chassis, bushing_carriage, clamp_carriage)


def bushing_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bushing_carriage = s3d.at(bushing_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", bushing_carriage, frame, kind="prismatic", range=(-419, 71))
    return bushing_carriage


def clamp_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp_carriage = s3d.at(clamp_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", clamp_carriage, frame, kind="prismatic", range=(-48, 439))
    return clamp_carriage


def mechanism_chassis_body():
    pieces = []
    pieces.append(s3d.transform(tube("thrust_washer_1_piece", 70, 10, 50), x=189.98, y=-47.55, z=250.02))
    pieces.append(s3d.transform(ladder_mounting_bracket("ladder_mounting_bracket_piece"), x=-0.02, y=-132.55, z=250.02))
    pieces.append(s3d.transform(tube("guide_sleeve_1_piece", 50, 70, 27.5), x=189.98, y=-47.55, z=66.02))
    pieces.append(s3d.transform(double_flanged_spool("double_flanged_spool_piece"), x=189.98, y=-47.55, z=66.02))
    pieces.append(s3d.transform(short_guide_tube("short_guide_tube_1_piece"), x=189.98, y=-47.55, z=250.02))
    pieces.append(s3d.transform(tube("split_bushing_2_piece", 60.49, 10, 50.49), x=189.98, y=-47.55, z=260.02))
    pieces.append(s3d.transform(drive_housing("drive_housing_piece"), x=-162.52, y=12.45, z=260.02, rx=90))
    pieces.append(s3d.transform(long_guide_tube("long_guide_tube_1_piece"), x=189.98, y=-47.55, z=66.02))
    pieces.append(s3d.transform(short_guide_tube("short_guide_tube_2_piece"), x=189.98, y=-47.55, z=159.02))
    pieces.append(s3d.transform(split_clamp_collar("split_clamp_collar_1_piece"), x=189.98, y=-47.55, z=238.52, rx=180))
    pieces.append(s3d.transform(short_guide_tube("short_guide_tube_3_piece"), x=189.98, y=-47.55, z=341.02))
    pieces.append(s3d.transform(tube("thrust_washer_2_piece", 70, 10, 50), x=189.98, y=-47.55, z=66.02))
    pieces.append(s3d.transform(tube("guide_sleeve_2_piece", 50, 70, 27.5), x=189.98, y=-47.55, z=250.02))
    pieces.append(s3d.transform(long_guide_tube("long_guide_tube_2_piece"), x=189.98, y=-47.55, z=434.02))
    return s3d.group("mechanism_chassis", *pieces)


def bushing_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", 60.49, 10, 50.49), z=-5)
    return s3d.group(name, piece)


def clamp_carriage_body(name):
    piece = s3d.transform(split_clamp_collar(f"{name}_piece"), z=-6.5, rx=180)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def ladder_mounting_bracket(name, w=660, d=170, h=500, plate_w=410, plate_t=25, rail=30, wall=2.5, rung_h=15, pitch=91):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(plate_w, plate_t), h, both=True), x=(plate_w - w) / 2, y=(plate_t - d) / 2
    )
    left = plate_w - w / 2 - rail / 2
    right = w / 2 - rail / 2
    front = (d - rail) / 2
    side = s3d.at(square_tube("left_rail", rail, wall, h), x=left, y=front)
    far = s3d.at(s3d.extrude("right_rail", s3d.rect(rail, rail), h, both=True), x=right, y=front)
    cross_w = right - left - rail
    ends = vertical_bars("end_rail", cross_w, rail, rail, 2, h - rail, (left + right) / 2, front)
    rungs = vertical_bars("rung", cross_w, rail, rung_h, 4, pitch, (left + right) / 2, front)
    return_post = s3d.at(square_tube("return_post", rail + 5, wall, h), x=left, y=-d / 2 + plate_t + (rail + 5) / 2)
    bridge = vertical_bars(
        "bridge", rail, front - (-d / 2 + plate_t), rail, 2, h - rail, left, (-d / 2 + plate_t + front) / 2
    )
    return s3d.join(plate, side, far, ends, rungs, return_post, bridge)


def square_tube(name, width, wall, length):
    ob = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    return s3d.pocket(ob, s3d.rect(width - 2 * wall, width - 2 * wall), on=ob.face("top"))


def vertical_bars(name, width, depth, height, count, pitch, x, y):
    ob = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    frames = s3d.grid(1, count, 0, pitch, on=s3d.Frame((x, y, 0), normal=(0, -1, 0)))
    return s3d.at(ob, on=frames, rx=90)


def double_flanged_spool(name, flange_d=200, flange_t=4, pitch=61, hub_d=80, bore_d=70):
    flange_offset = pitch / 2
    flange = s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True)
    upper = s3d.at(s3d.copy(flange), z=flange_offset)
    lower = s3d.at(flange, z=-flange_offset)
    hub = s3d.extrude("hub", s3d.circle(hub_d), pitch - flange_t, both=True)
    spool = s3d.join(lower, upper, hub)
    s3d.hole(spool, bore_d)
    return spool


def short_guide_tube(name, diameter=28, length=88, bore=20, bore_length=84):
    tube_ob = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(tube_ob, bore, depth=bore_length)
    return tube_ob


def drive_housing(name):
    return s3d.extrude(name, s3d.rect(335, 480), 410, both=True)


def long_guide_tube(name, diameter=28, length=92, bore_diameter=20, bore_length=88):
    tube_ob = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(tube_ob, bore_diameter, depth=bore_length, on=s3d.local(tube_ob, z=(length - bore_length) / 2))
    return tube_ob


def split_clamp_collar(
    name, outer_d=60.49, bore_d=50.49, upper_d=56.49, height=13, flange_h=5, hole_d=2, hole_pitch=53.47, hole_len=3.02
):
    r = outer_d / 2
    ri = bore_d / 2
    ru = upper_d / 2
    z0 = -height / 2
    shoulder = z0 + flange_h
    profile = [(ri, z0), (r, z0), (r, shoulder), (ru, shoulder), (ru, height / 2), (ri, height / 2)]
    collar = s3d.revolve(name, profile)
    frames = [s3d.Frame((x, 0, 2.47), normal=(0, 1, 0)) for x in (-hole_pitch / 2, hole_pitch / 2)]
    s3d.hole(collar, hole_d, on=frames, depth=hole_len)
    return collar
