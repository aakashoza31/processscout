import sand3d as s3d


def drill_press():
    frame_ = frame_body()
    screw_carriage = screw(frame_, "screw_carriage", x=-47.01, y=-0.52, z=51.6)
    part_b_body = drill_head(screw_carriage, "part_b_body", z=151.64)
    return s3d.assembly("drill_press", frame_, screw_carriage, part_b_body)


def screw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    screw_carriage = s3d.at(screw_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", screw_carriage, frame, kind="prismatic", range=(-20.3, 20.3))
    s3d.joint(f"{name}_spin", screw_carriage, frame, kind="continuous")
    return screw_carriage


def drill_head(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_fn(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-165.1, 0))
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def frame_body():
    base_piece = s3d.transform(base("base_piece"), x=-0.02, y=-0.65, z=45.25)
    return s3d.group("frame", base_piece)


def screw_carriage_body(name):
    piece = s3d.transform(lead_screw(f"{name}_piece"), z=50.04)
    return s3d.group(name, piece)


def part_b_body_fn(name):
    piece = s3d.transform(part_b(f"{name}_piece"), x=46.99, y=1.27, z=-19.05)
    return s3d.group(name, piece)


def base(name, w=127, d=76.2, h=38.1):
    lower_h = h * 2 / 3
    lower = s3d.at(s3d.extrude(name, s3d.rect(w, d), lower_h, both=True), z=-h / 6)
    upper_w = w * 0.3
    upper_h = h / 3
    upper = s3d.at(s3d.extrude("raised end", s3d.rect(upper_w, d), upper_h, both=True), x=w * 0.35, z=h / 3)
    s3d.join(lower, upper)
    s3d.hole(lower, 20.32, on=s3d.local(lower, x=-46.99, y=0.13, z=0), depth=25.4)
    return lower


def part_b(name, w=127, d=76.2, h=38.1, bore_d=20.32, bore_len=25.4, step_x=25.4, bore_x=-46.99, bore_y=-1.27):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = underside_relief(body, w, d, h - bore_len, step_x, h)
    return plate_bore(body, bore_d, bore_len, bore_x, bore_y)


def underside_relief(body, w, d, depth, step_x, h):
    relief_w = w / 2 + step_x
    tool = s3d.at(s3d.extrude("relief", s3d.rect(relief_w, d), depth), x=(step_x - w / 2) / 2, z=-h / 2)
    return s3d.cut(body, tool)


def plate_bore(body, diameter, depth, x, y):
    return s3d.hole(body, diameter, on=body.face("top").move(x=x, y=y), depth=depth)


def lead_screw(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.32), 203.2, both=True))
