import sand3d as s3d


def swiveling_elbow_pipe_assembly():
    elbow_pipe_group = elbow_pipe_group_body()
    swivel_tee = tee(elbow_pipe_group, "swivel_tee", x=-54.06, y=0.05, z=51.09, rx=90.04, ry=-29.09, rz=89.98)
    return s3d.assembly("swiveling_elbow_pipe_assembly", elbow_pipe_group, swivel_tee)


def tee(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swivel_tee = s3d.at(swivel_tee_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swivel_tee, frame, kind="continuous")
    return swivel_tee


def elbow_pipe_group_body():
    pipe_sleeve_1 = s3d.transform(pipe_sleeve("pipe_sleeve_1"), x=36.4, y=-0.56, z=12.95, rx=-0.91, ry=0.03, rz=0)
    pipe_sleeve_2 = s3d.transform(pipe_sleeve("pipe_sleeve_2"), x=-1.68, y=0.05, z=51.07, rx=0, ry=-89.97, rz=0)
    elbow_bend_piece = s3d.transform(elbow_bend("elbow_bend"), x=32.5, y=-0.02, z=47.12, rx=-90.03, ry=-0.91, rz=-90)
    return s3d.group("elbow_pipe_group", pipe_sleeve_1, pipe_sleeve_2, elbow_bend_piece)


def swivel_tee_body(name):
    piece = s3d.transform(tee_connector(f"{name}_piece"), x=0, y=0, z=19.84, rx=0, ry=-90, rz=90)
    return s3d.group(name, piece)


def pipe_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(28.58), 25.4, both=True)
    s3d.hole(ob, 25.4)
    return s3d.at(ob)


def tee_connector(name, height=50.8, outer=28.57, inner=25.4, branch_length=25.4, width=39.69):
    axis_x = width / 2 - branch_length
    body = s3d.at(s3d.extrude(name, s3d.circle(outer), height, both=True), x=axis_x)
    branch = s3d.at(s3d.extrude("branch", s3d.circle(outer), branch_length), x=axis_x, ry=90)
    body = s3d.join(body, branch)
    body = passages(body, inner, height, branch_length, axis_x, width / 2)
    return body


def passages(ob, diameter, height, length, axis_x, end_x):
    s3d.hole(ob, diameter, on=s3d.Frame((axis_x, 0, height / 2)), depth=height)
    s3d.hole(ob, diameter, on=s3d.Frame((end_x, 0, 0), normal=(1, 0, 0)), depth=length)
    return ob


def elbow_bend(name, width=28.58, reach=42.96, bend_d=50.8, bore_d=25.4):
    elbow = quarter_tube(name, bend_d / 2, width, bore_d)
    return s3d.at(elbow, rx=90, rz=270, y=reach / 2, z=-reach / 2)


def quarter_tube(name, radius, diameter, bore):
    profile = s3d.poly([s3d.arc(center=(radius, 0), r=diameter / 2)])
    outside = s3d.revolve(name, profile, angle=90)
    return s3d.shell(outside, (diameter - bore) / 2, open="start end")
