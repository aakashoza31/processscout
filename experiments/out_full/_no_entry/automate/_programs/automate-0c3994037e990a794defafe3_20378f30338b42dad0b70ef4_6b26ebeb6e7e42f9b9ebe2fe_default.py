import sand3d as s3d


def split_pillow_block():
    bearing_housing = bearing_housing_body()
    left_front_bolt = bolt(bearing_housing, "left_front_bolt", x=-30, y=10.02, z=16.5)
    right_rear_bolt = bolt(bearing_housing, "right_rear_bolt", x=30, y=-4.98, z=16.5)
    right_front_bolt = bolt(bearing_housing, "right_front_bolt", x=30, y=10.02, z=16.5)
    left_rear_bolt = bolt(bearing_housing, "left_rear_bolt", x=-30, y=-4.98, z=16.5)
    right_bushing = bushing(bearing_housing, "right_bushing")
    center_rear_bolt = bolt(bearing_housing, "center_rear_bolt", y=-12.48, z=16.5)
    left_bushing = bushing(bearing_housing, "left_bushing", side=-1)
    center_front_bolt = bolt(bearing_housing, "center_front_bolt", y=17.52, z=16.5)
    return s3d.assembly(
        "split_pillow_block",
        bearing_housing,
        left_front_bolt,
        right_rear_bolt,
        right_front_bolt,
        left_rear_bolt,
        right_bushing,
        center_rear_bolt,
        left_bushing,
        center_front_bolt,
    )


def bolt(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(bolt_body(name), on=frame)
    slide_frame = frame
    s3d.joint(f"{name}_slide", body, slide_frame, kind="prismatic", range=(-12.5, 0))
    s3d.joint(f"{name}_spin", body, slide_frame, kind="continuous")
    return body


def bushing(parent, name, side=1):
    frame = s3d.local(parent, 17.5 * side, 17.52, 25, 90, 0, 0)
    body = s3d.at(bushing_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-4.5, 4.5))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def bearing_housing_body():
    lower_bearing_base_piece = s3d.transform(
        lower_bearing_base("lower_bearing_base_piece"), x=0, y=2.52, z=12.5, rx=0, ry=0, rz=0
    )
    bearing_cap_piece = s3d.transform(bearing_cap("bearing_cap_piece"), x=0, y=2.52, z=31.25, rx=0, ry=0, rz=0)
    return s3d.group("bearing_housing", lower_bearing_base_piece, bearing_cap_piece)


def bolt_body(name):
    piece = s3d.transform(clamp_bolt(f"{name}_piece"), x=0, y=0, z=10.5, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def bushing_body(name):
    piece = s3d.transform(flanged_bushing(f"{name}_piece"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def clamp_bolt(name, shaft_d=4.5, shaft_length=25, head_flat=6.928):
    head_h = 4
    head_r = head_flat / (2 * 0.866)
    bevel_h = (head_r - 3.21) / 1.9626
    head = s3d.extrude("head", s3d.polygon(6, head_r * 2), head_h, both=True)
    head = s3d.at(head, z=-12.5)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), z=2)
    bevel = s3d.at(s3d.cone("bevel", 6.42, bevel_h, d2=head_r * 2), z=-14.5)
    bevel = s3d.intersect(bevel, s3d.copy(head))
    s3d.join(head, shaft, bevel)
    return head


def lower_bearing_base(name, length=90, depth=40, height=25, bore_d=4.5, race_d=15, race_pitch=35, end_step=10, rim=5):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(length, depth - 2 * rim), height - end_step, both=True),
        z=-end_step / 2,
    )
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(length - 2 * end_step, depth - 2 * rim), end_step, both=True),
        z=(height - end_step) / 2,
    )
    s3d.join(base, upper)
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(race_pitch, depth), height / 2, both=True), z=height / 4)
    stem = s3d.at(s3d.extrude("stem", s3d.rect(race_d, depth), height - rim, both=True), z=rim / 2)
    s3d.join(base, bridge, stem)
    bearing_lips(base, race_pitch, race_d + 2 * rim, depth, height)
    dovetail(base, length - 2 * end_step - 2 * rim, rim, depth, height)
    bearing_races(base, race_pitch, race_d, depth, height)
    mounting_holes(base, bore_d, race_pitch + height, depth - 2 * rim, race_d, height - rim * 2)
    return base


def bearing_lips(ob, pitch, diameter, depth, height):
    profile = s3d.poly(
        [
            (-diameter / 2, 0),
            s3d.arc(center=(0, 0), r=diameter / 2, start=180, end=360),
            (diameter / 2, 0),
        ]
    )
    lip = s3d.extrude("lip", profile, depth, both=True)
    lip = s3d.at(lip, rx=90, x=pitch / 2, z=height / 2)
    s3d.join(ob, lip, s3d.transform(s3d.copy(lip), mirror="x"))


def dovetail(ob, width, rise, depth, height):
    profile = s3d.poly(
        [
            (-width / 2 + rise, -height / 2),
            (width / 2 - rise, -height / 2),
            (width / 2, -height / 2 + rise),
            (-width / 2, -height / 2 + rise),
        ]
    )
    tool = s3d.at(s3d.extrude("dovetail", profile, depth, both=True), rx=90)
    s3d.cut(ob, tool)


def bearing_races(ob, pitch, diameter, depth, height):
    frame = s3d.Frame((0, depth / 2, height / 2), normal=(0, -1, 0))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def mounting_holes(ob, diameter, pitch, spacing, inner_spacing, reach):
    s3d.hole(ob, diameter, depth=reach, on=s3d.grid(2, 2, pitch, inner_spacing, on=ob.face("top")))
    s3d.hole(ob, diameter, depth=reach, on=s3d.grid(1, 2, 0, spacing, on=ob.face("top")))


def bearing_cap(name, w=70, d=40, t=12.5, mount_d=4.5, bore_d=15, end_depth=5, arch_d=25, mount_pitch=15):
    cap = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    bearing_cap_mounting_holes(cap, w, d, t, mount_d, end_depth, mount_pitch)
    bearing_bores(cap, w, d, t, bore_d)
    end_reliefs(cap, w, d, t, end_depth, arch_d)
    return cap


def bearing_cap_mounting_holes(cap, w, d, t, diameter, margin, pitch):
    s3d.hole(cap, diameter, on=s3d.grid(2, 2, w - 2 * margin, pitch).move(z=t / 2))
    s3d.hole(cap, diameter, on=s3d.grid(1, 2, 0, d - 2 * margin).move(z=t / 2))


def bearing_bores(cap, w, d, t, diameter):
    plane = s3d.Frame((0, d / 2, -t / 2), normal=(0, 1, 0))
    s3d.hole(cap, diameter, on=s3d.grid(2, 1, w / 2, on=plane))


def end_reliefs(cap, w, d, t, depth, diameter):
    corner_width = w / 4
    tool = s3d.extrude("end relief", s3d.rect(corner_width, depth), t, both=True)
    tool = s3d.at(tool, x=w / 2 - corner_width / 2, y=(d - depth) / 2)
    plane = s3d.Frame((w / 4, d / 2, -t / 2), normal=(0, 1, 0))
    s3d.hole(tool, diameter, on=plane)
    other = s3d.transform(s3d.copy(tool), mirror="x")
    pair = s3d.join(tool, other)
    opposite = s3d.transform(s3d.copy(pair), mirror="y")
    s3d.cut(cap, pair, opposite)


def flanged_bushing(name, flange_d=20, flange_h=5, stem_d=15, stem_l=40, bore_d=11):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_h, both=True), z=20)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=-2.5)
    body = s3d.join(flange, stem)
    s3d.hole(body, bore_d)
    return body
