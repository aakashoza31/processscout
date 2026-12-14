import math
import sand3d as s3d


def hand_crank_press():
    part_c = part_c_body()
    crank = crank_arm(part_c, "crank", x=-121.52, y=-56.91, z=221.46, ry=90)
    return s3d.assembly("hand_crank_press", part_c, crank)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank = s3d.at(crank_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank, frame, kind="continuous")
    return crank


def part_c_body():
    cam_block_1 = s3d.transform(cam_block("cam_block_1"), x=116.5, y=56.99, z=28.96)
    bearing_piece = s3d.transform(bearing_support("bearing_support"), x=-106.52, y=-56.91, z=146.46)
    cam_block_2 = s3d.transform(cam_block("cam_block_2"), x=-116.52, y=-56.91, z=23.23)
    return s3d.group("part_c_body", cam_block_1, bearing_piece, cam_block_2)


def crank_body(name):
    crank_piece = s3d.transform(crank_shaft(f"{name}_piece"), z=100, ry=90)
    return s3d.group(name, crank_piece)


def crank_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 200.0, both=True), ry=90)


def cam_block(name, w=70, d=50, h=45.36, end_r=5, left_z=1.21, right_z=-17.14):
    bottom = right_z - end_r
    top = bottom + h
    outline = cam_outline(w, top, end_r, left_z, right_z)
    part = s3d.extrude(name, outline, d, both=True)
    return s3d.at(part, rx=90, z=-(top + bottom) / 2)


def cam_outline(w, top, r, left_z, right_z):
    left = -w / 2 + r
    right = w / 2 - r
    angle = 260
    arc_end = (left + r * math.cos(math.radians(angle)), left_z + r * math.sin(math.radians(angle)))
    bottom = right_z - r
    curve = s3d.spline(
        [
            arc_end,
            (-right * 2 / 3, bottom + r * 2.528),
            (0, bottom + r * 0.888),
            (right * 2 / 3, bottom + r * 0.048),
            (right, bottom),
        ],
        tangents=((1, -0.5), (1, 0)),
    )
    return s3d.poly(
        [
            (-w / 2, top),
            (-w / 2, left_z),
            s3d.arc(center=(left, left_z), r=r, start=180, end=angle),
            curve,
            s3d.arc(center=(right, right_z), r=r, start=270, end=360),
            (w / 2, top),
        ]
    )


def bearing_support(name, width=30, depth=50, height=200):
    head_height = height / 4
    web_width = width / 3
    web_height = height - head_height
    head = s3d.at(s3d.extrude("head", s3d.rect(width, depth), head_height, both=True), z=height / 2 - head_height / 2)
    web = s3d.at(
        s3d.extrude("web", s3d.rect(web_width, depth), web_height, both=True),
        x=-width / 2 + web_width / 2,
        z=-height / 2 + web_height / 2,
    )
    support = s3d.join(head, web)
    s3d.hole(support, 25, on=s3d.Frame((0, 0, height * 0.375), normal=(1, 0, 0)))
    return support
