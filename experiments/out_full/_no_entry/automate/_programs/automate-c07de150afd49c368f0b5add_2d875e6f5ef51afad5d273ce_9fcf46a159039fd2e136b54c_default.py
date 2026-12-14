import sand3d as s3d


def adjustable_stand():
    stand = stand_body()
    carriage = height_adjuster(stand, "carriage", z=597)
    return s3d.assembly("adjustable_stand", stand, carriage, carriage=carriage)


def height_adjuster(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-637.9, 515.9))
    return carriage


def stand_body():
    stand_base_piece = s3d.transform(stand_base("stand_base_piece"), x=0, y=0, z=660.47, rx=0, ry=0, rz=0)
    return s3d.group("stand", stand_base_piece)


def carriage_body(name):
    cross_handle_piece = s3d.transform(cross_handle(f"{name}_cross_handle"), x=0, y=0, z=174.28, rx=0, ry=0, rz=0)
    adjustment_rod_piece = s3d.transform(adjustment_rod(f"{name}_adjustment_rod"), x=0, y=0, z=104.17, rx=0, ry=0, rz=0)
    return s3d.group(name, cross_handle_piece, adjustment_rod_piece)


def cross_handle(name, length=127, diameter=25.4):
    radius = diameter / 2
    body = s3d.loft(
        name,
        s3d.station(-length / 2, diameter, diameter),
        s3d.station(-length * 0.38, radius * 1.72, radius * 1.72),
        s3d.station(-length * 0.24, radius * 1.55, radius * 1.55),
        s3d.station(0, diameter, diameter),
        s3d.station(length * 0.24, radius * 1.55, radius * 1.55),
        s3d.station(length * 0.38, radius * 1.72, radius * 1.72),
        s3d.station(length / 2, diameter, diameter),
    )
    body = s3d.at(body, ry=90)
    relief = s3d.at(s3d.box("relief", 5.84, 15.37, 6.86), z=-radius + 6.86 / 2)
    return s3d.cut(body, relief)


def adjustment_rod(name, width=15.11, depth=11.94, length=126.49, hole_d=1.85, pitch=6.35, count=16):
    body = s3d.extrude(name, s3d.circle(width), length, both=True)
    limit = s3d.extrude("flats", s3d.rect(width, depth), length, both=True)
    body = s3d.intersect(body, limit)
    center = length / 2 - 2 * pitch - (count - 1) * pitch / 2
    return cross_holes(body, hole_d, depth, pitch, count, center)


def cross_holes(body, diameter, depth, pitch, count, center):
    face = s3d.Frame((0, -depth / 2, center), normal=(0, -1, 0))
    return s3d.hole(body, diameter, on=s3d.grid(1, count, 0, pitch, on=face))


def stand_base(
    name,
    width=111.1,
    depth=53.79,
    height=131.9,
    foot_t=6.35,
    post_d=22.23,
    bore_d=15.88,
    flat_spacing=12.7,
    datum=-3.9,
    taper=1.4,
):
    bottom = -height / 2 + datum
    foot = s3d.at(s3d.extrude(name, s3d.ellipse(width, depth), foot_t), z=bottom)
    post = s3d.at(s3d.extrude("post", s3d.circle(post_d), height - foot_t, taper=taper), z=bottom + foot_t)
    lip = s3d.at(s3d.cone("lip", bore_d, foot_t, d2=post_d), z=bottom + height - foot_t)
    body = s3d.join(foot, post, lip)
    return hollow_post(body, bore_d, flat_spacing, bottom + foot_t, height - foot_t)


def hollow_post(ob, diameter, flats, base, length):
    tool = s3d.cylinder("opening", diameter, length + 1)
    clip = s3d.box("flats", diameter, flats, length + 1)
    tool = s3d.intersect(tool, clip)
    return s3d.cut(ob, s3d.at(tool, z=base))
