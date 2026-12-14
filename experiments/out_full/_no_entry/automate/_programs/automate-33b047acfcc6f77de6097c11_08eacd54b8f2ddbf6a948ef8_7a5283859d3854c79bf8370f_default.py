import math
import sand3d as s3d


def pivot_cam_mount():
    fixed_mount = fixed_mount_body()
    rotating_cam = cam(fixed_mount, "rotating_cam", y=-15.92, z=57.12, rx=90)
    return s3d.assembly("pivot_cam_mount", fixed_mount, rotating_cam)


def cam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_cam = s3d.at(rotating_cam_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_cam, frame, kind="continuous")
    return rotating_cam


def fixed_mount_body():
    pivot_bushing_piece = s3d.transform(pivot_bushing("pivot_bushing_piece"), x=0, y=31.7, z=57.12, rx=0, ry=0, rz=0)
    mounting_bracket_piece = s3d.transform(
        mounting_bracket("mounting_bracket_piece"), x=0, y=-0.05, z=57.12, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_mount", pivot_bushing_piece, mounting_bracket_piece)


def rotating_cam_body(name):
    rotating_cam_piece = s3d.transform(pivot_cam(f"{name}_piece"), x=0, y=-14.83, z=-15.88, rx=-90, ry=0, rz=0)
    return s3d.group(name, rotating_cam_piece)


def pivot_bushing(name):
    ob = s3d.extrude(name, s3d.circle(21.46), 12.7, both=True)
    s3d.hole(ob, 12.7)
    return s3d.at(ob, rx=90)


def pivot_cam(
    name,
    foot_d=76.2,
    foot_h=31.75,
    lug_t=31.75,
    crown_d=50.8,
    hole_d=12.7,
    blend=5.08,
    bottom=-42.32,
    pivot_z=14.83,
):
    base_top = bottom + foot_h
    foot = s3d.at(s3d.cylinder(name, foot_d, foot_h), z=bottom)
    lug = cam_lug("lug", foot_d, lug_t, crown_d, base_top, pivot_z, blend)
    root = root_blend("root", foot_d, lug_t, base_top, blend)
    foot = s3d.join(foot, lug, root)
    return s3d.hole(foot, hole_d, on=s3d.Frame(origin=(0, 0, pivot_z), normal=(0, 1, 0)))


def cam_lug(name, width, thickness, diameter, bottom, center, blend):
    radius = diameter / 2
    angle = 22.5
    x = radius * math.cos(math.radians(angle))
    z = center + radius * math.sin(math.radians(angle))
    outline = s3d.poly(
        [
            (-width / 2, bottom - blend),
            (width / 2, bottom - blend),
            (width / 2, bottom),
            (x, z),
            s3d.arc(center=(0, center), r=radius, start=angle, end=180 - angle),
            (-width / 2, bottom),
        ]
    )
    lug = s3d.extrude(name, outline, thickness, both=True)
    lug = s3d.fillet(lug, blend, edges="top bottom")
    return s3d.at(lug, rx=90)


def root_blend(name, width, thickness, z, r):
    side = thickness / 2
    profile = s3d.poly(
        [
            (side, z),
            (side + r, z),
            s3d.arc(center=(side + r, z + r), r=r, start=270, end=180),
            (side, z),
        ]
    )
    half = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)
    other = s3d.transform(s3d.copy(half), mirror="y")
    root = s3d.join(half, other)
    limit = s3d.at(s3d.cylinder("limit", width, r * 2), z=z - r / 2)
    return s3d.intersect(root, limit)


def mounting_bracket(name, foot_d=152.4, bore_d=82.55, hole_d=12.7, pitch=41.27, web_t=9.53, foot_t=12.7, rise=38.1):
    bottom = -2 * foot_t
    shoulder = -foot_t
    foot = s3d.at(s3d.cylinder(name, foot_d, foot_t), z=bottom)
    foot = base_bore(foot, bore_d, foot_t, shoulder)
    web = conical_web(foot_d, rise, web_t, pitch, shoulder)
    twin = s3d.transform(s3d.copy(web), mirror="y")
    foot = s3d.join(foot, web, twin)
    return cross_bore(foot, hole_d, pitch, web_t)


def base_bore(ob, diameter, thickness, top):
    return s3d.hole(ob, diameter, depth=thickness, on=s3d.Frame((0, 0, top)))


def conical_web(diameter, rise, thickness, pitch, bottom):
    cone = s3d.at(s3d.cone("conical envelope", diameter, rise, d2=diameter - 2 * rise), z=bottom)
    slab = s3d.at(s3d.extrude("web", s3d.rect(diameter, thickness), rise), y=-pitch / 2, z=bottom)
    return s3d.intersect(slab, cone)


def cross_bore(ob, diameter, pitch, thickness):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, -(pitch + thickness) / 2, 0), normal=(0, -1, 0)))
