# PiWatt

This project's goal is to make a Raspberry Pi powered controller that has the ability to lower electricity bills. The idea behind the controller is that in a household there can be multiple non-time-critical-devices that consume electricity that don't need to be on all the time. For example: water heater or electric heating. By intelligently timing when thease devices use electricity, we can shift our usage to times when electricity prices are low - saving money in the prosess.

## Road Map

This is a hobby and learning project for me. I'm using this project to learn programming so there can be drastic changes to the program when I discover something I didn't know. To keep the project from derailing too much I have made a crude road map and divided the project into three/four stages.

```mermaid
flowchart LR
    start{Project start}
    stage1["Stage 1: Get it to work"]
    stage2["Stage 2: User interface"]
    stage3["Stage 3: Features & Integrations"]
    hardware{{"Hardware Design"}}
    
    start --> stage1 --> stage2 --> stage3
    stage1 --> hardware --> stage3

```

### Stage 1: Get it to work

In this stage the goal is to get the main components of the program to work properly. This means using the program to:

- Get data from [porssisahko.net](https://porssisahko.net)
- Use the data to define times when electricity should be used.
- Use the program to control Raspberry Pi's GPIO pins to control relays.

### Stage 2: User interface

In this stage the core components of the program are working. The goal is to make the program more user friendly by developing a user interface. In the user interface the user should be able to:

- Add their own API keys
- Modify user specific parameters, for ex. how long relays should be turned on
- See the electricity price predictions the program uses
- See how the program plans to optimise electricity usage based on price predictions
- Manually override the program logic so the user can adapt to unusual events, for ex. there is need to warm the house more

### Stage 3: Features & Integrations

In this stage the program's core components and user interface are working and functional. In this stage the goal is to add functionality to the program with added features and integrations:

- Home Assistant integration
- Feature to integrate weather data/predictions
- Ability to integrate solar panels
- Ability to graph data
- Notifications when electricity price is low or high

### Hardware desing

Hardware desing is important part of the project and can be classifyed as one additional stage in the project. But this being a "learn to program" project for me the hardware stage is seperated from the other stages.

The goal of this stage is choose the hardware and to create a easy to use 3d-printed case for them that can be mounted where neaded.
