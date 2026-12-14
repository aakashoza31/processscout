import sand3d as s3d


def bowl_rotator():
    cube_support = cube_support_body()
    bowl_rotor = bowl(cube_support, "bowl_rotor", x=-0.03, y=0.01, z=23.52)
    return s3d.assembly("bowl_rotator", cube_support, bowl_rotor)


def bowl(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bowl_rotor = s3d.at(bowl_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bowl_rotor, frame, kind="continuous")
    return bowl_rotor


def cube_support_body():
    mounting_cube_piece = s3d.transform(mounting_cube("mounting_cube_piece"), x=-0.03, y=0.01, z=142.92, rz=45)
    return s3d.group("cube_support", mounting_cube_piece)


def bowl_rotor_body(name):
    hemispherical_bowl_piece = s3d.transform(hemispherical_bowl(f"{name}_piece"), z=27.95)
    return s3d.group(name, hemispherical_bowl_piece)


def hemispherical_bowl(
    name,
    outer_d=196.89,
    inner_d=190.54,
    rim_d=200.7,
    rim_r=4.45,
    sphere_z=47,
    boss_d=38.61,
    bore_d=25.91,
    boss_top=27.95,
    boss_length=74.24,
    bore_depth=50.8,
    lip_t=6.35,
    opening=127,
):
    outer = s3d.at(s3d.sphere(name, outer_d), z=sphere_z - outer_d / 2)
    inner = s3d.at(s3d.sphere("inside", inner_d), z=sphere_z - inner_d / 2)
    bowl = s3d.cut(outer, inner)
    bowl = s3d.split(bowl, s3d.Frame((0, 0, sphere_z)), keep="below")
    rim = s3d.at(s3d.torus("rolled_rim", rim_d, 2 * rim_r), z=sphere_z)
    lip = square_lip(inner_d, lip_t, opening, sphere_z)
    boss = central_boss(boss_d, bore_d, boss_length, bore_depth, boss_top)
    return s3d.join(bowl, rim, lip, boss)


def square_lip(diameter, thickness, opening, top):
    lip = s3d.at(s3d.cylinder("lip", diameter, thickness), z=top - thickness)
    tool = s3d.at(
        s3d.extrude("square_opening", s3d.rect(opening, opening), thickness, taper=-45),
        z=top - thickness,
        rz=45,
    )
    return s3d.cut(lip, tool)


def central_boss(diameter, bore, length, depth, top):
    boss = s3d.at(s3d.cylinder("boss", diameter, length), z=top - length)
    return s3d.hole(boss, bore, depth=depth, on=boss.face("top"))


def mounting_cube(name):
    return s3d.extrude(name, s3d.rect(127.0, 127.0), 127.0, both=True)
