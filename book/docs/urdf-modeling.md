---
sidebar_position: 3
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# URDF for Humanoids

In the previous chapters, we've focused on the software and communication aspects of ROS 2. Now, let's turn our attention to the physical structure of a robot. To do this, we use the **Unified Robot Description Format (URDF)**. URDF is a cornerstone of the ROS ecosystem, providing a standardized way to represent a robot's physical configuration.

## What is URDF?

URDF is an XML format used to describe all the physical elements of a robot. This includes:

-   **Links**: The rigid parts of the robot (e.g., limbs, torso).
-   **Joints**: The connections between links, which define how they can move relative to each other.

By creating a URDF file, you can create a full kinematic and dynamic model of your robot. This model can then be used by various ROS 2 tools for visualization, simulation, and planning.

A URDF file describes a tree of links and joints. The tree has a single root link, and all other links are connected to it through a chain of joints.

```text
[Diagram: A tree structure with "base_link" as the root. Branches connect to "torso", "left_arm", "right_arm", and "head".]
```

## URDF Core Components In-Depth

Let's explore the main tags in a URDF file.

### `<robot>`: The Root Element

The entire URDF description is enclosed within the `<robot>` tag. It has a single attribute, `name`, which is the name of the robot.

### `<link>`: The Physical Parts

A link represents a rigid part of the robot.

-   **`<visual>`**: This element describes the visual appearance of the link. It's what you see in a visualizer like RViz.
    -   **`<geometry>`**: Defines the shape of the link. It can be a `<box>`, `<cylinder>`, `<sphere>`, or a `<mesh>` for more complex shapes.
    -   **`<material>`**: Defines the color and texture of the link.
    -   **`<origin>`**: A transform that positions the geometry within the link's frame.
-   **`<collision>`**: This element describes the collision geometry of the link. It's used by physics engines for collision detection. For performance, the collision geometry is often a simplified version of the visual geometry (e.g., using a cylinder to approximate a complex arm link). This reduces the computational load of collision checking.
-   **`<inertial>`**: This element describes the dynamic properties of the link: its mass, center of mass (`<origin>`), and moments of inertia (`<inertia>`). These values are crucial for accurate physics simulation. For instance, a robot with a high center of mass will be less stable, and the simulator needs correct inertial properties to capture this behavior.

### `<joint>`: Connecting the Links

A joint connects two links together and defines their relative motion.

-   **Joint Types**:
    -   `revolute`: A hinge joint that rotates around a single axis with limits.
    -   `continuous`: Similar to a revolute joint, but without limits (e.g., a wheel).
    -   `prismatic`: A sliding joint that moves along an axis with limits.
    -   `fixed`: A rigid connection between two links. This is useful for logically grouping parts of a robot.
    -   `floating`: Allows for 6-DOF movement.
    -   `planar`: Allows for motion in a 2D plane.
-   **`<parent>` and `<child>`**: These tags define the two links that the joint connects.
-   **`<origin>`**: Defines the transform from the parent link's frame to the child link's frame.
-   **`<axis>`**: The axis of rotation or translation for revolute and prismatic joints.
-   **`<limit>`**: For revolute and prismatic joints, this tag defines the joint limits (`lower` and `upper`), as well as the maximum `effort` and `velocity`.

## A Simple Humanoid Model

Let's create a very simple URDF model of a humanoid robot. It will have a base, a torso, and a head.

```xml title="static/code/urdf-modeling/humanoid.urdf"
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.1 0.1 0.02"/>
      </geometry>
      <material name="grey">
        <color rgba="0.5 0.5 0.5 1"/>
      </material>
    </visual>
  </link>
  <link name="torso">
    <visual>
      <geometry>
        <box size="0.3 0.2 0.5"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 0.8 1"/>
      </material>
    </visual>
  </link>
  <joint name="base_to_torso" type="fixed">
    <parent link="base_link"/>
    <child link="torso"/>
    <origin xyz="0 0 0.26"/>
  </joint>
  <link name="head">
    <visual>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="white">
        <color rgba="1 1 1 1"/>
      </material>
    </visual>
  </link>
  <joint name="torso_to_head" type="revolute">
    <parent link="torso"/>
    <child link="head"/>
    <origin xyz="0 0 0.3"/>
    <axis xyz="0 0 1"/>
    <limit lower="-1.57" upper="1.57" effort="10" velocity="1"/>
  </joint>
</robot>
```
You can find the full code for this example at [`static/code/urdf-modeling/humanoid.urdf`](/code/urdf-modeling/humanoid.urdf).

## Xacro: A More Powerful Way to Write URDF

Writing complex URDF files by hand can be tedious and error-prone. **Xacro** (XML Macros) is a pre-processor for URDF that adds features like variables, macros, and math expressions, making your URDF files more readable and maintainable. To use a Xacro file, you first need to convert it to a URDF file using the `xacro` command-line tool: `ros2 run xacro xacro my_robot.xacro > my_robot.urdf`.

Here's our simple humanoid converted to a Xacro file.

```xml title="static/code/urdf-modeling/humanoid.xacro"
<?xml version="1.0"?>
<robot name="simple_humanoid" xmlns:xacro="http://www.ros.org/wiki/xacro">

  <xacro:property name="torso_width" value="0.3"/>
  <xacro:property name="torso_depth" value="0.2"/>
  <xacro:property name="torso_height" value="0.5"/>
  <xacro:property name="head_radius" value="0.1"/>

  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.1 0.1 0.02"/>
      </geometry>
      <material name="grey">
        <color rgba="0.5 0.5 0.5 1"/>
      </material>
    </visual>
  </link>

  <link name="torso">
    <visual>
      <geometry>
        <box size="${torso_width} ${torso_depth} ${torso_height}"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 0.8 1"/>
      </material>
    </visual>
  </link>

  <joint name="base_to_torso" type="fixed">
    <parent link="base_link"/>
    <child link="torso"/>
    <origin xyz="0 0 ${torso_height/2 + 0.01}"/>
  </joint>

  <xacro:macro name="head_macro" params="prefix parent">
    <link name="${prefix}_head">
      <visual>
        <geometry>
          <sphere radius="${head_radius}"/>
        </geometry>
        <material name="white">
          <color rgba="1 1 1 1"/>
        </material>
      </visual>
    </link>

    <joint name="${parent}_to_${prefix}_head" type="revolute">
      <parent link="${parent}"/>
      <child link="${prefix}_head"/>
      <origin xyz="0 0 ${torso_height/2 + head_radius}"/>
      <axis xyz="0 0 1"/>
      <limit lower="-1.57" upper="1.57" effort="10" velocity="1"/>
    </joint>
  </xacro:macro>

  <xacro:head_macro prefix="main" parent="torso"/>

</robot>
```
You can find this example at [`static/code/urdf-modeling/humanoid.xacro`](/code/urdf-modeling/humanoid.xacro).

## Visualizing the URDF

ROS 2 provides tools to visualize your URDF model. A common tool is RViz. With the `urdf_tutorial` package, you can easily view your model.

Run the following command in your terminal:
`ros2 launch urdf_tutorial display.launch.py model:=<path_to_humanoid.urdf>`

This will open RViz and display your simple humanoid model. In RViz, you can see the visual representation of your robot. You can also display the robot's coordinate frames (TFs) to debug the placement of your links and joints. For movable joints, a slider will appear in the "Joint State Publisher" window, allowing you to move the joint and see the robot model update in real-time.

## Mini-Exercises

1.  **Add Arms**: Add two arms to the simple humanoid model. Each arm should have a shoulder and an elbow joint.
2.  **Wheeled Robot**: Create a URDF model of a simple two-wheeled robot.
3.  **Xacro Macro**: Create a Xacro macro for a leg and add two legs to your humanoid model.

This has been a brief introduction to URDF. It is a powerful tool for robot modeling, and understanding it is essential for working with navigation, manipulation, and simulation in ROS 2.