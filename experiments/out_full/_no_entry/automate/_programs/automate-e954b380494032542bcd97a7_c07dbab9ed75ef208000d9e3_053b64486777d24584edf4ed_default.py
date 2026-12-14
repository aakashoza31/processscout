import sand3d as s3d


def arbor_press():
    part_c = part_c_body()
    sliding_crosshead = crosshead_carriage(part_c, "sliding_crosshead", x=-12.07, y=107.93, z=37.89, rx=-90)
    left_handle = handle(sliding_crosshead, "left_handle", x=-20.81, y=-9.53, z=-203.2, ry=-90)
    right_handle = handle(sliding_crosshead, "right_handle", x=42.1, y=-9.52, z=-12.7, ry=90)
    return s3d.assembly("arbor_press", part_c, sliding_crosshead, left_handle, right_handle)


def crosshead_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_crosshead = s3d.at(sliding_crosshead_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_crosshead, frame, kind="prismatic", range=(-21.6, 21.6))
    return sliding_crosshead


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_body_obj = s3d.at(handle_body(name), on=frame)
    s3d.joint(f"{name}_slide", handle_body_obj, frame, kind="prismatic", range=(-6.4, 6.4))
    return handle_body_obj


def part_c_body():
    piece = s3d.transform(part_c("part_c"), x=0, y=3, z=38.1)
    return s3d.group("part_c_body", piece)


def sliding_crosshead_body(name):
    piece = s3d.transform(crosshead(f"{name}_piece"), x=11.91, y=-9.53, z=-107.95, ry=90, rz=-90)
    return s3d.group(name, piece)


def handle_body(name):
    piece = s3d.transform(handle_rod(f"{name}_piece"), z=-31.75, rx=90)
    return s3d.group(name, piece)


def crosshead(name, length=215.9, depth=23.81, height=19.05):
    half = length / 2
    hole_x = 95.25
    notch_center = -31.75
    notch_half = 12.7
    notch_depth = 12.7
    left_notch = notch_center - notch_half
    right_notch = notch_center + notch_half
    profile = s3d.poly(
        [
            (-half, -height / 2),
            (half, -height / 2),
            (half, height / 2),
            (right_notch, height / 2),
            (notch_center, height / 2 - notch_depth),
            (left_notch, height / 2),
            (-half, height / 2),
        ]
    )
    bar = s3d.extrude(name, profile, depth, both=True)
    s3d.hole(bar, 6.35, on=s3d.grid(2, 1, hole_x * 2))
    return s3d.at(bar, rx=90)


def handle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 63.5, both=True), rx=90)


def part_c(name, w=127, d=127, h=76.2, bore_d=19.05):
    flange_t = h / 4
    core_h = h - 2 * flange_t
    core_w = w - 25.4
    base = s3d.at(s3d.extrude("base", s3d.rect(w, d), flange_t, both=True), z=-h / 2 + flange_t / 2)
    top = s3d.at(s3d.extrude("top", s3d.rect(w, d), flange_t, both=True), z=h / 2 - flange_t / 2)
    core = s3d.at(s3d.extrude("core", s3d.rect(core_w, core_w), core_h, both=True))
    body = s3d.join(base, top, core)
    s3d.hole(body, bore_d, on=body.face("top"), depth=flange_t)
    passage = s3d.at(s3d.extrude("passage", s3d.rect(25.4, core_h / 2), d, both=True), rx=90, z=core_h / 4)
    s3d.cut(body, passage)
    return body
