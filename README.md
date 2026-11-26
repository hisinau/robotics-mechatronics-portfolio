<div align="center">

# Портфолио по мехатронике и робототехнике

**Mechatronics & Robotics Portfolio**

Учебные проекты и практические работы в мехатронике, робототехнике и компьютерном зрении.

<a href="#портфолио-на-русском">Русская версия</a> · <a href="#portfolio-in-english">English version</a>

</div>

---

## Портфолио на русском

В репозитории собраны курсовые проекты и лабораторные работы по мехатронике и робототехнике. В описаниях отмечено, какие части выполнялись самостоятельно, а какие — в команде.

### Проекты

| Проект | Формат | Мой вклад |
|---|---|---|
| [Тест дистанционного управления роботом](projects/remote-robot-control-test/) | Командный курсовой проект | Сборка робота, анализ UML-диаграмм и работа над электрической схемой. Архитектуру системы разрабатывали совместно с одногруппником. Для дистанционного управления использовались MQTT, Mosquitto и Docker. |
| [Реечный захват для 3D-печати](projects/rack-and-pinion-gripper/) | Командный курсовой проект | Разработал 3D-модель захвата в КОМПАС-3D. Электрическую схему и управляющий код подготовил одногруппник. |
| [Моделирование мобильного робота с дифференциальным приводом](projects/mobile-robot-ros2-simulation/) | Командный курсовой проект | Самостоятельно создал 3D-модель робота. Симуляцию в ROS 2 и RViz выполнял совместно с одногруппником. |
| [Роботизированная ячейка с ABB IRB 2600](projects/abb-irb-2600-robot-cell/) | Индивидуальный проект | Самостоятельно выполнил CAD-проект ячейки, кинематический анализ и расчёты динамики и прочности, опираясь на опыт одногруппников с похожими работами. В проект входят чертежи, модели и скрипт символьных преобразований. |
| [Фильтр Калмана](projects/kalman-filter/) | Индивидуальная лабораторная работа | Смоделировал зашумлённые данные датчика положения и фильтровал их с использованием FilterPy. |
| [Основные операции в OpenCV](projects/opencv-image-processing/) | Индивидуальная лабораторная работа | Выполнил базовую обработку изображений средствами OpenCV. |
| [Обнаружение объекта по цвету](projects/opencv-color-object-detection/) | Индивидуальная лабораторная работа | Реализовал поиск по цветовым маскам в BGR и HSV и определение положения найденного объекта. |

<table>
  <tr>
    <td align="center"><img src="projects/abb-irb-2600-robot-cell/assets/abb-intermediate-assembly-drawing.png" alt="Промежуточный сборочный чертёж ABB IRB 2600" width="450"><br>Сборочный чертёж ABB IRB 2600</td>
    <td align="center"><img src="projects/mobile-robot-ros2-simulation/assets/mobile-robot-portfolio-preview.png" alt="Трёхмерная модель мобильного робота" width="450"><br>Модель мобильного робота</td>
  </tr>
</table>

### Материалы

- [Скрипт символьных преобразований](projects/abb-irb-2600-robot-cell/src/forward_kinematics.py)
- [Параметры Денавита — Хартенберга](projects/abb-irb-2600-robot-cell/assets/D-H-parameters-of-the-IRB-2600-robot.png)
- [CAD-модели и чертежи ABB IRB 2600](projects/abb-irb-2600-robot-cell/cad/)
- [STEP-экспорт робота ABB IRB 2600 (ZIP; перед использованием распаковать)](projects/abb-irb-2600-robot-cell/cad/abb-robot-irb-2600-12-1-85-1.snapshot.6/abb-irb-2600-step-export.zip)
- [Отчёты и промежуточные материалы проекта ABB IRB 2600](projects/abb-irb-2600-robot-cell/reports/)

### Инструменты

Python · OpenCV · SymPy · FilterPy · ROS 2 · RViz · КОМПАС-3D · MQTT · Mosquitto · Docker

---

## Portfolio in English

This repository contains coursework and practical assignments in mechatronics and robotics. Each entry identifies the work completed individually and the parts developed with a teammate.

### Projects

| Project | Format | My contribution |
|---|---|---|
| [Remote robot control test](projects/remote-robot-control-test/) | Team coursework | Robot assembly, UML diagram analysis, and work on the electrical schematic. The system architecture was developed jointly with a teammate. MQTT, Mosquitto and Docker were used for remote control. |
| [Rack-and-pinion gripper for 3D printing](projects/rack-and-pinion-gripper/) | Team coursework | Designed the gripper in KOMPAS-3D. A teammate prepared the electrical schematic and control code. |
| [Differential-drive mobile robot simulation](projects/mobile-robot-ros2-simulation/) | Team coursework | Created the robot's 3D model. Developed the ROS 2 and RViz simulation jointly with a teammate. |
| [ABB IRB 2600 robotic cell](projects/abb-irb-2600-robot-cell/) | Individual project | Independently completed the CAD cell design, kinematic analysis, dynamics and strength calculations, drawing on classmates' experience with similar projects. Includes CAD models, drawings and a symbolic transformation script. |
| [Kalman filter](projects/kalman-filter/) | Individual lab assignment | Simulated noisy position-sensor data and filtered it with FilterPy. |
| [OpenCV image processing](projects/opencv-image-processing/) | Individual lab assignment | Performed basic image processing with OpenCV. |
| [Color-based object detection](projects/opencv-color-object-detection/) | Individual lab assignment | Implemented BGR and HSV color masks and calculated the detected object's position. |

<table>
  <tr>
    <td align="center"><img src="projects/abb-irb-2600-robot-cell/assets/abb-intermediate-assembly-drawing.png" alt="ABB IRB 2600 intermediate assembly drawing" width="450"><br>ABB IRB 2600 assembly drawing</td>
    <td align="center"><img src="projects/mobile-robot-ros2-simulation/assets/mobile-robot-portfolio-preview.png" alt="3D model of a mobile robot" width="450"><br>Mobile robot model</td>
  </tr>
</table>

### Materials

- [Symbolic transformation script](projects/abb-irb-2600-robot-cell/src/forward_kinematics.py)
- [Denavit–Hartenberg parameters](projects/abb-irb-2600-robot-cell/assets/D-H-parameters-of-the-IRB-2600-robot.png)
- [ABB IRB 2600 CAD models and drawings](projects/abb-irb-2600-robot-cell/cad/)
- [ABB IRB 2600 STEP export (ZIP; extract before use)](projects/abb-irb-2600-robot-cell/cad/abb-robot-irb-2600-12-1-85-1.snapshot.6/abb-irb-2600-step-export.zip)
- [ABB IRB 2600 reports and working documents](projects/abb-irb-2600-robot-cell/reports/)

### Tools

Python · OpenCV · SymPy · FilterPy · ROS 2 · RViz · KOMPAS-3D · MQTT · Mosquitto · Docker
