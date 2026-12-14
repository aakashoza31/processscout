import sand3d as s3d


def electronics_enclosure():
    case_shell = case_shell_body()
    sliding_cover = sliding_cover_(case_shell, "sliding_cover", x=-0.04, y=27.95, z=25)
    return s3d.assembly("electronics_enclosure", case_shell, sliding_cover, sliding_cover=sliding_cover)


def sliding_cover_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_cover = s3d.at(sliding_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_cover, frame, kind="prismatic", range=(-25, 0))
    return sliding_cover


def case_shell_body():
    enclosure_case_piece = enclosure_case("case_shell_piece")
    enclosure_case_piece = s3d.transform(enclosure_case_piece, x=-0.04, y=-0.05, z=12.5)
    return s3d.group("case_shell", enclosure_case_piece)


def sliding_cover_body(name):
    cover_piece = cover(f"{name}_piece")
    cover_piece = s3d.transform(cover_piece, x=0, y=-28, z=0.5, rz=-90)
    return s3d.group(name, cover_piece)


def cover(name, w=63, d=53, t=1):
    plate = s3d.extrude(name, s3d.rect(w, d, r=2), t, both=True)
    s3d.hole(plate, 3, on=[(28, 23), (28, -23), (-28, 0)], csk=(5, 90))
    s3d.hole(plate, 1.4, on=[(-21, 9), (-21, -9)])
    s3d.hole(plate, 3.5, on=(18, -17))
    slot = s3d.at(s3d.extrude("slot", s3d.rect(8, 14), t + 1, both=True), x=-22, y=9)
    key_stem = s3d.at(s3d.extrude("key_stem", s3d.rect(2, 7), t + 1, both=True), x=0, y=17)
    key_bowl = s3d.at(s3d.cylinder("key_bowl", 3.5, t + 1), x=0, y=11, z=-(t + 1) / 2)
    s3d.cut(plate, slot, key_stem, key_bowl)
    return plate


def enclosure_case(name, w=53, d=63, h=25, t=1, corner=2, screw=3, post_d=4, post_h=5, notch_w=10, notch_depth=15):
    case = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", cavity_outline(w, d, t, corner), h - t), z=-h / 2 + t)
    case = s3d.cut(case, cavity)
    s3d.hole(case, screw, on=s3d.grid(2, 1, w - 7).move(y=-d / 2 + 3.5))
    s3d.hole(case, screw, on=(0, d / 2 - 3.5))
    case = floor_post(case, -14.5, 14.5, post_d, post_h, t, h)
    case = floor_post(case, 19.5, -19.5, post_d, post_h, t, h)
    notch = s3d.at(s3d.box("rim_notch", notch_w, t * 3, notch_depth), x=-1.5, y=-d / 2, z=h / 2 - notch_depth)
    side = s3d.at(s3d.box("side_window", t * 3, 9, 7), x=w / 2, y=17, z=-7.5)
    end = s3d.at(s3d.box("end_window", 16, t * 3, 3), x=-17, y=d / 2, z=-2.5)
    return s3d.cut(case, notch, side, end)


def floor_post(case, x, y, diameter, height, t, h):
    post = s3d.at(s3d.cylinder("floor_post", diameter, height), x=x, y=y, z=-h / 2 + t)
    case = s3d.join(case, post)
    s3d.hole(case, diameter / 2, on=(x, y))
    return case


def cavity_outline(w, d, t, r):
    x = w / 2 - t
    y = d / 2 - t
    a = x - r
    b = y - r
    return s3d.poly(
        [
            (-x, b),
            s3d.arc(center=(-a, b), r=r, start=180, end=90),
            (-4.5, y),
            s3d.arc(center=(-4.5, b), r=r, start=90, end=0),
            (-2.5, 27.5),
            s3d.arc(center=(-0.5, 27.5), r=r, start=180, end=270),
            (0.5, 25.5),
            s3d.arc(center=(0.5, 27.5), r=r, start=270, end=360),
            (2.5, b),
            s3d.arc(center=(4.5, b), r=r, start=180, end=90),
            (a, y),
            s3d.arc(center=(a, b), r=r, start=90, end=0),
            (x, -23.5),
            s3d.arc(center=(a, -23.5), r=r, start=0, end=-90),
            (22.5, -25.5),
            s3d.arc(center=(22.5, -27.5), r=r, start=90, end=180),
            (20.5, -b),
            s3d.arc(center=(18.5, -b), r=r, start=0, end=-90),
            (-18.5, -y),
            s3d.arc(center=(-18.5, -b), r=r, start=270, end=180),
            (-20.5, -27.5),
            s3d.arc(center=(-22.5, -27.5), r=r, start=0, end=90),
            (-a, -25.5),
            s3d.arc(center=(-a, -23.5), r=r, start=270, end=180),
        ]
    )
