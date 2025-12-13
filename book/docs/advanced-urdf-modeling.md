---
sidebar_position: 10
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Advanced URDF Modeling

In the previous chapters, we've learned the basics of URDF. Now, we'll dive into some more advanced topics that will allow you to create more realistic and functional robot models for simulation in Gazebo.

## Gazebo-specific Materials

While the standard URDF `<material>` tag is great for defining basic colors in RViz, Gazebo has its own material system that allows for more realistic rendering, including textures and reflections. You can specify Gazebo-specific materials using the `<gazebo>` tag.

```xml
<gazebo reference="my_link">
  <material>Gazebo/Green</material>
</gazebo>
```

For textured models, it's best to use Collada (`.dae`) files for your meshes, as they can include texture information.

## Transmissions: Connecting to `ros2_control`

The `<transmission>` tag is a crucial element for connecting your URDF to the `ros2_control` framework. It links a joint to an actuator, allowing you to control the joint's movement.

```xml
<transmission name="my_joint_transmission">
  <type>transmission_interface/SimpleTransmission</type>
  <joint name="my_joint">
    <hardwareInterface>hardware_interface/PositionJointInterface</hardwareInterface>
  </joint>
  <actuator name="my_motor">
    <hardwareInterface>hardware_interface/PositionJointInterface</hardwareInterface>
    <mechanicalReduction>1</mechanicalReduction>
  </actuator>
</transmission>
```

The `<hardwareInterface>` tag specifies the type of control you want to have over the joint (e.g., position, velocity, or effort).

## `ros2_control` in URDF

The `<ros2_control>` tag is where you define the command and state interfaces for your joints that will be used by `ros2_control`.

```xml
<ros2_control name="GazeboSystem" type="system">
  <hardware>
    <plugin>gz_ros2_control/GazeboSimSystem</plugin>
  </hardware>
  <joint name="my_joint">
    <command_interface name="position">
      <param name="min">-1.57</param>
      <param name="max">1.57</param>
    </command_interface>
    <state_interface name="position"/>
    <state_interface name="velocity"/>
  </joint>
</ros2_control>
```

## The Gazebo ROS 2 Control Plugin

To bring it all together, you need to add the `gazebo_ros2_control` plugin to your URDF. This plugin will parse your `<ros2_control>` tags and load the necessary controllers.

```xml
<gazebo>
  <plugin
    name="gz_ros2_control"
    filename="libgz_ros2_control.so">
    <robot_param>robot_description</robot_param>
  </plugin>
</gazebo>
```

## Best Practices for Advanced URDF

-   **Use Xacro**: For any non-trivial robot model, use Xacro to make your URDF files more modular and maintainable.
-   **Organize your files**: Keep your URDF files, meshes, and materials in a well-organized directory structure.
-   **Separate visual and collision models**: Use simplified collision models to improve simulation performance.
-   **Validate your URDF**: Use the `check_urdf` command to check your URDF for errors.

## Mini-Exercises

1.  **Add textures**: Create a simple robot model and add textured materials to its links.
2.  **Control a joint**: Create a robot with a single revolute joint and use `ros2_control` to control its position.
3.  **Build a complex robot**: Use Xacro to build a complex robot model with multiple limbs and sensors.

By mastering these advanced URDF concepts, you can create realistic and functional robot models that are ready for simulation and control with ROS 2.