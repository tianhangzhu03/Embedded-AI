---
title: "KWS Pre Script"
subtitle: "5–6 Minute Version"
geometry: margin=0.9in
fontsize: 11pt
---

# Slide 1

Good afternoon everyone. My topic today is *Wake-Word and Keyword Spotting for Wearable AI*. I use wearable KWS as a concrete case study, but the larger question is simple: once a trigger sits in front of a much stronger on-device assistant, what exactly should that trigger layer optimize for?

# Slide 2

I want to start from a real product rather than from a benchmark. In April 2025, Meta rolled out Live AI and Live Translation to Ray-Ban Meta glasses. In that setting, “Hey Meta” is no longer waking a tiny command recognizer. It is opening a richer assistant loop that can keep listening, keep reasoning, and keep responding.

So a false wake-up is no longer just a speech error. It becomes a battery, latency, and privacy problem.

# Slide 3

That is the framing for the whole talk. The trigger is now the gatekeeper for the assistant stack. Once we accept that framing, the design problem is no longer just accuracy. It becomes four things at once: always-on cost, local rejection, personalization, and post-deployment stability.

# Slide 4

This figure shows the energy cliff behind that framing. On the always-on side, representative operating points are about 45 nanowatts for a wake-up recurrent core, about 0.25 milliwatts for a compact KWS loop, and about 8.2 milliwatts for an always-on labeling loop.

On the assistant side, the scale jumps dramatically. Recent mobile measurements for 2B to 3B language models report about 8.5 to 13.8 watts of sustained power, and about 0.58 to 0.76 joules per generated token. The units are not identical, but the scale gap is the point: a wake-word mistake no longer wakes a tiny model; it wakes a system.

# Slide 5

Given that cliff, the trigger layer has four responsibilities. It has to stay always on under a micro-watt-to-milliwatt budget. It has to reject most audio locally before escalation. It has to support personalization with very little enrollment data. And it has to remain stable after deployment drift.

That is why I treat wearable KWS as a control layer, not just a small detector.

# Slide 6

This figure is the systems backbone of the talk. The upper path is the online path: streaming audio, front-end DSP, a tiny Stage 1 trigger, smoothing, thresholding, then either local rejection or escalation. The first key point is that most audio should die locally.

The second key point is in the lower path. The same trigger is personalized at setup time and then adapted after deployment. So this is not just a pipeline. It is a lifecycle. I unpack this in more detail in the paper, but for the talk this one figure ties the whole system together.

# Slide 7

The next issue is false triggers. Some are boring but common: television speech, nearby conversations, or phrases that just sound close to the wake word. Some are malicious, like replay or presentation attacks.

The key point is that you cannot solve all of that with one threshold at the end. Some filtering has to happen early, through conditioning or cheap spatial cues. Most of the work still happens inside the detector, through scoring, smoothing, and thresholding. Then a small number of survivors can pay for stronger verification. So the design goal is not “run a big anti-spoofing model all the time.” The design goal is to stay cheap most of the time, and only spend more when the evidence starts to look convincing.

# Slide 8

Now add personalization. I do not think this is only a UX feature. In the good case, audio enrollment gives you a lightweight owner-specific filter. The system is no longer only asking, “does this sound like the keyword?” It is also partly asking, “does this sound like this user saying the keyword?”

That is useful, because it can suppress non-owner speech. But it also makes the operating point more fragile. If enrollment is short, or if we move to more flexible trigger definitions, the boundary gets harder to calibrate.

# Slide 9

This figure shows the extreme version of that trade-off: text-specified triggers. The left side is the attractive part. Setup gets easier because there is no spoken enrollment.

But the middle and right side show the bill. Once the target is text or phonemes, the system has to do cross-modal matching, and the acoustic prior becomes weaker. That means near-miss pronunciations and confusable phrases become harder to reject cleanly.

So this is lower setup friction, but not lower system complexity. It moves work away from enrollment and into verification and rejection. I go into the literature behind that in more detail in the paper.

# Slide 10

At this point I want to call the third problem by its real name: continual learning on the extreme edge. After deployment, the task is still the same, but the data distribution moves. The user sounds different, the device sits differently, and the background changes.

That creates the usual plasticity-versus-stability tension. If we update too aggressively, we forget older but still valid conditions. If we update too conservatively, we never catch up with the new domain. On a wearable device that trade-off is harsher, because the replay buffer may be only a few kilobytes or a few tens of kilobytes.

# Slide 11

These plots make that trade-off concrete. A classifier-only update on GAP9 fits within about 10 kilobytes of writable memory, finishes in 14 seconds, and costs about 806 millijoules. That is the kind of update that at least starts to look wearable.

There is also a useful embedding result here: GSC35 error drops from 30.08 percent to 24.34 percent, so small updates can still matter.

But the lower plot shows the limit very clearly. DS-CNN self-learning stays in the single-digit joule range, while a heavier model like ResNet15 reaches 86.8 joules. That is already a noticeable chunk of an earbud battery. So the real question is not whether continual learning works in principle. It is whether the update cost can be spread over long periods of cheap idle listening.

# Slide 12

The fourth issue is hardware efficiency at the memory level. On the extreme edge, MAC count is not the whole story. Once weights or state spill out of SRAM, moving data starts to cost more than doing arithmetic.

That is why quantization matters here. INT8, INT4, and even INT2 are not just compression tricks. They are ways to reduce bandwidth and the cost of keeping state resident.

# Slide 13

This figure is just a compact way to read the hardware story.

Start from the left. DRAM access is much more expensive than arithmetic.  
Then move to the middle. Lower precision is not only a compression story. It is really a bandwidth story.  
Then look to the right. Compute-in-memory tries to cut weight movement directly, and event-driven sensing tries to spend power only when the acoustic scene actually changes.

So this is not a separate hardware topic. It is the same systems problem, just pushed deeper into the memory hierarchy and the sensor front end.

# Slide 14

That leads to evaluation. I am not saying every benchmark should do everything. Narrow benchmarks are often useful on purpose.

The real issue is scope-claim mismatch. A system can look strong on clip-level recognition and still fail on long-form false alarms. It can report personalization gain without showing non-owner rejection. And it can report adaptation gain without showing whether the update cost is survivable on-device.

# Slide 15

I want to close with four takeaways.

First, wearable KWS is now a gatekeeping problem, not a tiny speech front end.  
Second, rejection has to happen locally before escalation.  
Third, once personalization and post-deployment updates enter the loop, this becomes a real continual-learning problem on the extreme edge.  
And fourth, memory movement, security, and update cost are part of the algorithm, not just implementation detail.

# Slide 16

Thank you.
