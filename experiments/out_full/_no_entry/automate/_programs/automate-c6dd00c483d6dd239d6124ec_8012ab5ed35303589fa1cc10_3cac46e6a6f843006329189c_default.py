import sand3d as s3d


def double_cardan_joint():
    input_yoke = input_yoke_body()
    input_spider_ = spider_yoke(input_yoke, "input_spider_", x=5.33, y=32.35, z=28.5, rx=-90, ry=20.39)
    output = spider_yoke(
        input_spider_.yoke,
        "output",
        x=82.55,
        z=-63.5,
        rz=57.4,
        spider_piece_rx=90,
        spider_piece_ry=0,
        yoke_ry=-26.86,
        yoke_rz=-90,
        yoke_x=-25.4,
        yoke_y=0,
    )
    return s3d.assembly("double_cardan_joint", input_yoke, input_spider_, output)


def spider_yoke(
    parent,
    stem,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    spider_piece_rx=0,
    spider_piece_ry=90,
    yoke_x=0,
    yoke_y=25.4,
    yoke_ry=52.13,
    yoke_rz=180,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spider = s3d.at(spider_body(f"{stem}_spider", rx=spider_piece_rx, ry=spider_piece_ry), on=frame)
    s3d.joint(f"{stem}_spider_spin", spider, frame, kind="continuous")
    yoke_frame = s3d.local(spider, yoke_x, yoke_y, 25.4, 90, yoke_ry, yoke_rz)
    yoke = s3d.at(yoke_body(f"{stem}_yoke"), on=yoke_frame)
    s3d.joint(f"{stem}_yoke_spin", yoke, yoke_frame, kind="continuous")
    return s3d.assembly(stem, spider, yoke, spider=spider, yoke=yoke)


def input_yoke_body():
    joint_yoke_3 = s3d.transform(joint_yoke("joint_yoke_3"), x=46.6, y=64.1, z=28.5)
    return s3d.group("input_yoke", joint_yoke_3)


def spider_body(name, rx=0, ry=90):
    piece = s3d.transform(joint_spider(f"{name}_piece"), x=0, y=0, z=25.4, rx=rx, ry=ry, rz=0)
    return s3d.group(name, piece)


def yoke_body(name):
    piece = s3d.transform(joint_yoke(f"{name}_piece"), x=41.27, y=0, z=-31.75, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def joint_spider(name, span=50.8, shaft_d=12.7, cross_d=9.53, cross_len=21.2, pitch=29.6):
    main = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), span, both=True), ry=90)
    cross = s3d.at(s3d.extrude("cross_shaft", s3d.circle(cross_d), cross_len, both=True), rx=90)
    copies = s3d.at(cross, on=s3d.grid(1, 2, 0, pitch))
    s3d.join(main, copies)
    return main


def joint_yoke(name, w=101.6, d=63.5, t=19.05, bore=12.7, opening=25.4, neck=25.4, pin_pitch=82.55):
    end_x = w / 2
    inner_x = neck / 2
    half_open = opening / 2
    outline = s3d.poly(
        [
            (-end_x, -d / 2),
            (end_x, -d / 2),
            (end_x, -half_open),
            (inner_x, -half_open),
            (inner_x, half_open),
            (end_x, half_open),
            (end_x, d / 2),
            (-end_x, d / 2),
            (-end_x, half_open),
            (-inner_x, half_open),
            (-inner_x, -half_open),
            (-end_x, -half_open),
        ],
        fillet=5,
    )
    body = s3d.extrude(name, outline, t, both=True)
    pins = s3d.grid(2, 1, pin_pitch).turn(rx=90)
    s3d.hole(body, bore, on=pins)
    return body
