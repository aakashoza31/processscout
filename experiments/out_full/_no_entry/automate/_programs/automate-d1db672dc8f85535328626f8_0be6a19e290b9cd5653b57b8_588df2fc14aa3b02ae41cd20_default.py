import sand3d as s3d


def sliding_tray_mechanism():
    root_link = root_link_body()
    rotating_tray = tray(root_link, "rotating_tray", x=-67.69, y=-139.74, z=12.7, rz=133.75)
    sliding_handle = handle(rotating_tray, "sliding_handle", x=-192.85, y=-65.56, z=12.7, rx=90, rz=46.25)
    swing_link = link(rotating_tray, "swing_link", x=-74.3, y=-77.61, rx=180, rz=-171.69)
    front_pin = pin(rotating_tray, "front_pin", z=-5.08, rx=180, rz=-133.75)
    rear_pin = pin(rotating_tray, "rear_pin", x=-74.3, y=-77.61, z=-5.08, rx=180, rz=-133.75)
    return s3d.assembly(
        "sliding_tray_mechanism", root_link, rotating_tray, sliding_handle, swing_link, front_pin, rear_pin
    )


def tray(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tray_body = s3d.at(rotating_tray_body(name), on=frame)
    s3d.joint(f"{name}_spin", tray_body, frame, kind="continuous")
    return tray_body


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_body = s3d.at(sliding_handle_body(name), on=frame)
    s3d.joint(f"{name}_slide", handle_body, frame, kind="prismatic", range=(0, 492.8))
    return handle_body


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_body = s3d.at(swing_link_body(name), on=frame)
    s3d.joint(f"{name}_spin", link_body, frame, kind="continuous")
    return link_body


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_body = s3d.at(pin_body_part(name), on=frame)
    s3d.joint(f"{name}_slide", pin_body, frame, kind="prismatic", range=(0, 7.6))
    s3d.joint(f"{name}_spin", pin_body, frame, kind="continuous")
    return pin_body


def root_link_body():
    piece = s3d.transform(pivot_link("pivot_link_1"), x=-55.4, y=-152.58, z=25.4, rz=133.75)
    return s3d.group("root_link", piece)


def rotating_tray_body(name):
    piece = s3d.transform(tray_base(f"{name}_piece"), x=59.61, y=-150.78, z=6.35, rz=-133.75)
    return s3d.group(name, piece)


def sliding_handle_body(name):
    piece = s3d.transform(slider_handle(f"{name}_piece"), x=6.35, y=0, z=-12.7, rx=90)
    return s3d.group(name, piece)


def swing_link_body(name):
    piece = s3d.transform(pivot_link(f"{name}_piece"), x=-17.78, y=0, z=-12.7, rx=180)
    return s3d.group(name, piece)


def pin_body_part(name):
    piece = s3d.transform(guide_pin(f"{name}_piece"), x=0, y=0, z=-20.32)
    return s3d.group(name, piece)


def pivot_link(name, length=45.72, width=10.16, height=25.4):
    right_r = width / 2
    left_r = right_r / 2
    right_x = length / 2 - right_r
    left_x = -length / 2 + left_r
    left_y = -right_r / 2
    outline = s3d.poly([(left_x, left_y + left_r), (right_x, right_r), (right_x, -right_r), (left_x, left_y - left_r)])
    body = s3d.extrude(name, outline, height, both=True)
    left_cap = s3d.at(s3d.extrude("left_cap", s3d.circle(left_r * 2), height, both=True), x=left_x, y=left_y)
    right_cap = s3d.at(s3d.extrude("right_cap", s3d.circle(right_r * 2), height, both=True), x=right_x)
    s3d.join(body, left_cap, right_cap)
    s3d.hole(body, width / 4, on=(right_x, 0))
    return body


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.29), 40.64, both=True))


def slider_handle(name, width=12.7, depth=30.48, height=22.86, shaft_d=9.65, shaft_length=25.4):
    head_depth = depth - shaft_length
    head = s3d.at(s3d.extrude(name, s3d.rect(width, head_depth), height, both=True), y=(depth - head_depth) / 2)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), rx=90, y=-2.54)
    return s3d.join(head, shaft)


def tray_base(name, w=254, length=508, height=38.1, ball_d=25.4, pitch_r=25.66):
    t = height / 3
    r = w / 2 - t
    cy = length / 4
    base = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    base = s3d.at(base, z=-height / 2 + t / 2)
    upper = s3d.at(s3d.extrude("rim", s3d.rect(w, length), height - t), z=-height / 2 + t)
    cavity = s3d.poly(
        [
            (-r, -length / 2 + 3 * t),
            (r - t, -length / 2 + t),
            (r, -length / 2 + t),
            (r, cy),
            s3d.arc(center=(0, cy), r=r, start=0, end=180),
            (-r, -length / 2 + 3 * t),
        ]
    )
    upper = s3d.pocket(upper, cavity, depth=height - t, on=upper.face("top"))
    base = s3d.join(base, upper)
    guides = guide_walls(t, cy, r, height - t)
    base = s3d.join(base, s3d.at(guides, z=-height / 2 + t))
    posts = s3d.cylinder("posts", ball_d, height - t)
    posts = s3d.at(posts, on=s3d.ring(3, pitch_r, start=30, on=s3d.Frame((t * 0.9, cy + t * 1.69, -height / 2 + t))))
    return s3d.join(base, posts)


def guide_walls(t, cy, r, h):
    inner_r = r - t * 2
    outer_r = r - t
    wall_profile = s3d.poly(
        [
            (outer_r, -cy * 1.8),
            (outer_r, cy),
            s3d.arc(center=(0, cy), r=outer_r, start=0, end=60),
            (inner_r / 2, cy + inner_r * 0.866),
            s3d.arc(center=(0, cy), r=inner_r, start=60, end=0),
            (t * 4.3, cy - t * 4.5),
            (t * 4.3, cy - t * 6.5),
            (inner_r, cy - t * 9),
            (inner_r, -cy * 1.8),
        ]
    )
    walls = s3d.extrude("curved guide", wall_profile, h)
    triangle = s3d.extrude("deflector", s3d.poly([(-t * 7, t * 2.5), (-t * 5.5, t * 8), (-t * 4.5, 0)]), h)
    top_triangle = s3d.extrude(
        "upper deflector", s3d.poly([(-t * 8, cy + t), (-t * 6.5, cy + t * 4), (-t * 3.5, cy + t * 4.5)]), h
    )
    tab = s3d.at(s3d.extrude("tab", s3d.rect(t, t * 3), h), x=-t * 3, y=cy + t * 6.5, rz=30)
    rail_profile = s3d.poly(
        [
            (t * 4.3, -cy / 2),
            (t * 4.8, -cy / 2),
            (t * 4.8, -cy * 1.1),
            (t * 3.8, -cy * 1.25),
            (t * 3.5, -cy * 1.22),
            (t * 4.3, -cy * 1.08),
        ]
    )
    rail = s3d.extrude("rail", rail_profile, h)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    return s3d.join(walls, triangle, top_triangle, tab, rail, twin)
