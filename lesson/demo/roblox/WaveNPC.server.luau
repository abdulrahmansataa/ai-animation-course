-- Roblox example: an NPC waves three times when a player presses its prompt.
-- The wave is written as keyframes in code (a KeyframeSequence), so nothing is uploaded:
-- KeyframeSequenceProvider:RegisterKeyframeSequence gives an id that works in Studio playtests.
-- To use the wave in a published game, open it in the Animation Editor and publish it there,
-- or make one with generate_animation, then put the real asset id in ANIM_ID.
local Players = game:GetService("Players")
local KeyframeSequenceProvider = game:GetService("KeyframeSequenceProvider")

local ANIM_ID = nil -- e.g. "rbxassetid://1234567890" once you have a published animation

-- 1. Build the NPC: an R15 character from a HumanoidDescription
local desc = Instance.new("HumanoidDescription")
desc.HeadColor = Color3.fromRGB(234, 184, 146)
desc.LeftArmColor, desc.RightArmColor = desc.HeadColor, desc.HeadColor
desc.TorsoColor = Color3.fromRGB(35, 64, 216)
desc.LeftLegColor = Color3.fromRGB(30, 30, 40)
desc.RightLegColor = desc.LeftLegColor

local npc = Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R15)
npc.Name = "NPC"
npc:PivotTo(CFrame.new(0, 3, -8) * CFrame.Angles(0, math.pi, 0)) -- facing the spawn point
npc.HumanoidRootPart.Anchored = true
npc.Parent = workspace

local humanoid = npc:FindFirstChildOfClass("Humanoid")
local animator = humanoid:FindFirstChildOfClass("Animator") or Instance.new("Animator", humanoid)

-- 2. The wave as keyframes: shoulder up, elbow swings left/right three times, arm down
local function pose(name, cframe, weight, children)
	local p = Instance.new("Pose")
	p.Name = name
	p.CFrame = cframe or CFrame.identity
	p.Weight = weight or 1
	for _, child in children or {} do
		child.Parent = p
	end
	return p
end

local function keyframe(time, shoulderDeg, elbowDeg)
	local k = Instance.new("Keyframe")
	k.Time = time
	-- Only the right arm moves; the poses above it only pass the chain down (weight 0)
	pose("HumanoidRootPart", nil, 0, {
		pose("LowerTorso", nil, 0, {
			pose("UpperTorso", nil, 0, {
				pose("RightUpperArm", CFrame.Angles(0, 0, math.rad(shoulderDeg)), 1, {
					pose("RightLowerArm", CFrame.Angles(0, 0, math.rad(elbowDeg)), 1),
				}),
			}),
		}),
	}).Parent = k
	return k
end

local wave = Instance.new("KeyframeSequence")
wave.Name = "Wave"
wave.Priority = Enum.AnimationPriority.Action
wave.Loop = false
-- (time in seconds, shoulder angle, elbow angle)
local KEYS = { { 0, 0, 0 }, { 0.35, 160, 0 }, { 0.6, 160, 30 }, { 0.85, 160, -20 },
	{ 1.1, 160, 30 }, { 1.35, 160, -20 }, { 1.6, 160, 30 }, { 1.85, 160, 0 }, { 2.3, 0, 0 } }
for _, key in KEYS do
	keyframe(key[1], key[2], key[3]).Parent = wave
end
wave.Parent = game:GetService("ServerStorage") -- open it here in the Animation Editor to edit or publish

local animation = Instance.new("Animation")
animation.AnimationId = ANIM_ID or KeyframeSequenceProvider:RegisterKeyframeSequence(wave)
local track = animator:LoadAnimation(animation)

-- 3. The prompt the player presses
local prompt = Instance.new("ProximityPrompt")
prompt.ActionText = "Say hi"
prompt.ObjectText = "NPC"
prompt.HoldDuration = 0
prompt.Parent = npc.HumanoidRootPart

prompt.Triggered:Connect(function(player)
	print(player.Name .. " said hi, NPC waves")
	track:Play()
end)
print("WaveNPC ready: walk to the NPC and press E")
