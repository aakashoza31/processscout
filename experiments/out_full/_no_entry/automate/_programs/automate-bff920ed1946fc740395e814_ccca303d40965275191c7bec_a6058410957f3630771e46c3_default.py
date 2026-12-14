import math
import sand3d as s3d


def hose_clamp():
    part_f = part_f_body()
    clamp_carriage = carriage(part_f, "clamp_carriage", x=-36.62, y=-9.15, z=204.6, ry=-90)
    left_screw_carriage = screw_carriage(clamp_carriage, "left_screw_carriage", y=24.98, z=8.34, ry=-90, rz=90)
    right_screw_carriage = screw_carriage(clamp_carriage, "right_screw_carriage", y=24.99, z=-81.66, ry=-90, rz=90)
    return s3d.assembly("hose_clamp", part_f, clamp_carriage, left_screw_carriage, right_screw_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(clamp_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(-10, 10))
    return carriage_body


def screw_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    screw_body = s3d.at(screw_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", screw_body, frame, kind="prismatic", range=(-5.2, 5.2))
    return screw_body


def part_f_body():
    left_lug = s3d.transform(left_clamp_lug("part_f_body_left_clamp_lug"), x=-0.8, y=-19.92, z=201.72)
    right_lug = s3d.transform(right_clamp_lug("part_f_body_right_clamp_lug"), x=-0.8, y=19.92, z=201.72)
    band = s3d.transform(clamp_band("part_f_body_clamp_band"), x=-0.8, y=0, z=99.81)
    return s3d.group("part_f_body", left_lug, right_lug, band)


def clamp_carriage_body(name):
    hinge = s3d.transform(hinge_pin(f"{name}_hinge_pin"), y=0.22, z=-36.66, ry=90)
    pin = s3d.transform(clamp_pin(f"{name}_clamp_pin"), y=18.3, z=-36.66, ry=90)
    return s3d.group(name, hinge, pin)


def screw_carriage_body(name):
    piece = s3d.transform(clamp_screw(f"{name}_piece"), z=25.84, rx=-90, rz=180)
    return s3d.group(name, piece)


def hinge_pin(name, length=100, diameter=10, bore_d=6.5):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(diameter), length, both=True), ry=90, y=-0.22)
    s3d.hole(shaft, bore_d, on=s3d.grid(2, 1, 90).move(y=0))
    return shaft


def clamp_pin(name, length=100, diameter=10, bore_diameter=7):
    pin = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90)
    holes = s3d.ring(2, length / 2 - diameter / 2, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.hole(pin, bore_diameter, on=holes)
    return pin


def clamp_screw(
    name, shaft_d=6.5, shaft_l=47.84, tip_d=4, head_d=20, head_base=24.16, tip_end=-25.84, socket_w=5, pitch=1
):
    major_d = shaft_d + pitch
    shaft = s3d.thread(name, major_d, shaft_l, pitch)
    shaft = s3d.at(shaft, rx=-90, y=head_base - shaft_l)
    tip = screw_tip(major_d, tip_d, tip_end)
    head = screw_head(head_d, head_base, socket_w)
    return s3d.join(shaft, tip, head)


def screw_tip(d, small_d, end):
    length = (d - small_d) / 2 / math.tan(math.radians(30))
    return s3d.at(s3d.cone("tip", small_d, length, d2=d), rx=-90, y=end)


def screw_head(d, base, socket):
    radius = d / 2
    center = base - radius * 0.8
    head = s3d.at(s3d.sphere("head", d), z=-radius)
    head = s3d.at(head, y=center)
    clip = s3d.at(s3d.extrude("cap_limit", s3d.rect(d, d), radius, both=True), y=base + radius / 2)
    clip = s3d.at(clip, rx=90)
    head = s3d.intersect(head, clip)
    s3d.pocket(head, s3d.rect(socket, socket), depth=radius, on=s3d.Frame((0, base + radius, 0), (0, 1, 0)))
    return head


def left_clamp_lug(
    name,
    length=75,
    wall=0.5,
    bend_d=100,
    curl_d=11,
    bend_y=-33.91,
    bend_z=38.29,
    curl_y=10.77,
    curl_z=2.88,
    bend_start=-70,
    bend_angle=20,
    curl_start=130,
    curl_angle=220,
):
    profile = lug_section(
        wall, bend_d / 2, curl_d / 2, (bend_y, bend_z), (curl_y, curl_z), bend_start, bend_angle, curl_start, curl_angle
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)


def lug_section(t, r, R, c, C, a, s, b, v):
    def point(center, radius, angle):
        return (center[0] + radius * math.cos(math.radians(angle)), center[1] + radius * math.sin(math.radians(angle)))

    return s3d.poly(
        [
            point(c, r, a),
            s3d.arc(center=c, r=r, start=a, end=a + s),
            point(C, R - t, b),
            s3d.arc(center=C, r=R - t, start=b, end=b - v),
            point(C, R, b - v),
            s3d.arc(center=C, r=R, start=b - v, end=b),
            point(c, r - t, a + s),
            s3d.arc(center=c, r=r - t, start=a + s, end=a),
        ]
    )


def right_clamp_lug(
    name,
    length=75,
    width=32.54,
    height=16.76,
    thickness=0.5,
    curl_d=11,
    bend_d=100,
    bend_y=33.91,
    bend_z=38.29,
    curl_angle=220,
    bend_angle=20,
    start_angle=49,
):
    curl_r = curl_d / 2
    curl_y = -width / 2 + curl_r
    curl_z = height / 2 - curl_r
    profile = right_clamp_lug_lug_section(
        curl_y, curl_z, bend_y, bend_z, curl_r, bend_d / 2, thickness, start_angle, curl_angle, bend_angle
    )
    return s3d.extrude(name, profile, length, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))


def right_clamp_lug_lug_section(cy, cz, by, bz, cr, br, t, start, curl_sweep, bend_sweep):
    return s3d.poly(
        [
            s3d.arc(center=(cy, cz), r=cr, start=start + curl_sweep, end=start),
            s3d.arc(center=(by, bz), r=br - t, start=start + 180, end=start + 180 + bend_sweep),
            s3d.arc(center=(by, bz), r=br, start=start + 180 + bend_sweep, end=start + 180),
            s3d.arc(center=(cy, cz), r=cr - t, start=start, end=start + curl_sweep),
        ]
    )


def clamp_band(name, length=75, outer_d=200, bore_d=199):
    outer = s3d.at(s3d.cylinder("outer", outer_d, length), ry=90, x=-length / 2, z=0.19)
    inner = s3d.at(s3d.cylinder("bore", bore_d, length + 2), ry=90, x=-(length + 2) / 2, z=0.19)
    band = s3d.cut(outer, inner)
    slit = s3d.at(s3d.box("slit", length + 2, 1, outer_d / 2), z=0.19 + outer_d / 4)
    return s3d.cut(band, slit)
