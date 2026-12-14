import math
import sand3d as s3d


def ventilation_fan():
    base_panel = base_panel_body()
    ventilated_case = case(base_panel, "ventilated_case", x=20.08, y=-21.02, z=4.9)
    upper_guard = fan_guard(ventilated_case, "upper_guard", x=-8.13, y=9.06, z=31.65)
    return s3d.assembly("ventilation_fan", base_panel, ventilated_case, upper_guard)


def case(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ventilated_case = s3d.at(ventilated_case_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", ventilated_case, frame, kind="prismatic", range=(-3, 0))
    return ventilated_case


def fan_guard(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_guard = s3d.at(upper_guard_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", upper_guard, frame, kind="prismatic", range=(-20, 0))
    return upper_guard


def base_panel_body():
    piece = s3d.transform(bottom_grille("bottom_grille"), x=-0.05, y=0.04, z=2.72)
    return s3d.group("base_panel", piece)


def ventilated_case_body(name):
    piece = s3d.transform(fan_housing(f"{name}_piece"), x=-20.13, y=21.06, z=8.15)
    return s3d.group(name, piece)


def upper_guard_body(name):
    piece = s3d.transform(top_guard(f"{name}_piece"), x=-12, y=12, z=-6.75)
    return s3d.group(name, piece)


def bottom_grille(
    name,
    w=55.1,
    d=56.88,
    t=5.35,
    plate_t=3,
    hex_d=8.5,
    pitch=13.85,
    row_pitch=8.5,
    corner_r=6.09,
    boss_d=7,
    boss_h=1.85,
    mount_d=6,
    hole_d=2.5,
    mount_x=20.12,
    mount_y=21.06,
    bevel=0.75,
):
    bottom = -t / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner_r), plate_t), z=bottom)
    vent_pattern(plate, hex_d, pitch, row_pitch, bevel)
    pads = s3d.at(s3d.cylinder("pads", boss_d, boss_h), on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y), z=bottom + plate_t)
    plate = s3d.join(plate, pads)
    lips = s3d.at(
        s3d.cylinder("lips", hole_d + 1, t - plate_t - boss_h),
        on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y),
        z=bottom + plate_t + boss_h,
    )
    plate = s3d.join(plate, lips)
    mounting_holes(plate, hole_d, mount_d, mount_x, mount_y, bevel)
    return plate


def vent_pattern(plate, diameter, pitch, row_pitch, bevel):
    profile = s3d.polygon(6, diameter)
    top = s3d.bbox(plate, "+Z")
    s3d.pocket(plate, profile, on=s3d.grid(2, 1, pitch, on=top).move(y=2 * row_pitch))
    s3d.pocket(plate, profile, on=s3d.grid(3, 1, pitch, on=top).move(y=row_pitch))
    s3d.pocket(plate, profile, on=s3d.grid(2, 1, pitch, on=top))
    s3d.pocket(plate, profile, on=s3d.grid(3, 1, pitch, on=top).move(y=-row_pitch))
    s3d.pocket(plate, profile, on=s3d.grid(2, 1, pitch, on=top).move(y=-2 * row_pitch))
    s3d.chamfer(plate, bevel, edges="cut")


def mounting_holes(plate, hole_d, counter_d, x, y, bevel):
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, 2 * x, 2 * y))
    underside = s3d.bbox(plate, "-Z")
    s3d.hole(
        plate,
        counter_d,
        depth=1 + bevel,
        csk=(counter_d + 2 * bevel, 90),
        on=s3d.grid(2, 2, 2 * x, 2 * y, on=underside),
    )


def fan_housing(
    name, w=55.1, d=56.88, h=20, wall=2, corner=6.09, aperture=31, post_d=7, screw_d=3, vent_pitch=5, vent_w=2
):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    s3d.chamfer(body, wall, edges="top")
    inside = s3d.at(s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h, both=True), z=-wall)
    s3d.cut(body, inside)
    s3d.pocket(body, s3d.rect(aperture, aperture), on=body.face("top"))
    add_posts(body, w, d, h, wall, post_d, screw_d)
    add_lobes(body, aperture, h, wall, post_d, screw_d)
    add_vents(body, w, h, wall, vent_pitch, vent_w)
    add_windows(body, d, h, wall)
    s3d.hole(body, 5.5, on=s3d.Frame((0, -21.06, h / 2)), csk=(6, 90))
    return body


def add_posts(body, w, d, h, wall, post_d, screw_d):
    frames = s3d.grid(2, 2, 40.24, 42.12)
    post = s3d.at(s3d.cylinder("post", post_d, 16.65), z=h / 2 - wall - 16.65)
    s3d.join(body, s3d.at(post, on=frames))
    s3d.hole(body, screw_d, on=s3d.grid(2, 2, 40.24, 42.12, on=s3d.Frame((0, 0, h / 2))))


def add_lobes(body, aperture, h, wall, post_d, screw_d):
    pitch = aperture - post_d
    lobes = s3d.at(s3d.cylinder("aperture_lobe", post_d + wall, wall), z=h / 2 - wall)
    s3d.join(body, s3d.at(lobes, on=s3d.grid(2, 2, pitch, pitch)))
    s3d.hole(body, screw_d, on=s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((0, 0, h / 2))))


def add_vents(body, w, h, wall, pitch, width):
    tool = s3d.extrude("vent", s3d.rect(width, h - 2 * wall, r=width / 2), w + wall, both=True)
    tool = s3d.at(tool, rx=90, ry=90)
    s3d.cut(body, s3d.at(tool, on=s3d.grid(1, 7, 0, pitch)))


def add_windows(body, d, h, wall):
    tool = s3d.extrude("connector", s3d.rect(9, 7), wall * 2, both=True)
    tool = s3d.at(tool, rx=90, x=-13.12, y=-d / 2, z=-4.65)
    s3d.cut(body, tool)
    large = s3d.extrude("large_connector", s3d.rect(16, 16), wall * 2, both=True)
    s3d.cut(body, s3d.at(large, rx=90, x=5, y=d / 2, z=-0.15))


def top_guard(name, w=35, d=35, h=13.5, bore_d=28.5, screw_d=2.75, wall=2, corner=4, bevel=3, rib=1.2, ellipse_width=7):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    s3d.chamfer(body, bevel, edges="top")
    cavity = s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h + wall, both=True)
    s3d.cut(body, cavity)
    lid = s3d.at(s3d.extrude("rim", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), wall), z=h / 2 - wall)
    s3d.hole(lid, bore_d)
    band = elliptical_band(bore_d, ellipse_width, rib, wall)
    bands = s3d.at(band, on=s3d.ring(4, 0, angle=180 - 45), z=h / 2 - wall)
    s3d.join(lid, bands)
    s3d.join(body, lid)
    s3d.hole(body, screw_d, on=s3d.grid(2, 2, w - 2 * (corner + wall / 2), d - 2 * (corner + wall / 2)))
    return body


def elliptical_band(length, width, rib, height):
    band = s3d.extrude("ellipse rib", s3d.ellipse(length + rib, width), height)
    inner = s3d.extrude("ellipse opening", s3d.ellipse(length - rib, width - 2 * rib), height)
    return s3d.cut(band, inner)
