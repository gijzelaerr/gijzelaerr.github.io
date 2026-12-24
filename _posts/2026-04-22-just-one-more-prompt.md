---
title: "Just one more prompt"
date: 2026-04-22 09:09:36 +0000
description: "Ten weeks of Claude, and what it did to me"
tags: [AI, Agents]
image: /images/writing/just-one-more-prompt/1.jpg
original_name: Substack
original_url: https://gijsmolenaar.substack.com/p/just-one-more-prompt
---

About ten weeks ago I wrote a post on an internal Slack channel at work, trying to put into words something I couldn’t quite sort out. I’d been back from parental leave for two weeks. I’d just started using Claude with MCP integrations for code search, deployments, logs, and tickets, and for the first time I could feel the productivity jump people had been talking about. Things that used to take me a week were taking an afternoon.

That should have been pure good news. It wasn’t, quite. Sitting next to the excitement was a much less comfortable feeling. I’d spent 27 years reading, studying, hacking, building up the kind of hard-won knowledge that used to feel like a moat in this industry. And now, seemingly overnight, anyone who could afford \$200 a month had a tool that could reproduce a big chunk of it. I tried to describe the feeling and the closest honest analogy I could find was being told someone you care about is terminally ill. A sudden, irreversible shift into a new reality, with no path back to the old normal.

I called it a superposition. Excited and depressed at the same time, about the same thing. I ended the post with “let’s see how I feel in two weeks.”

Ten weeks later I’m writing this. To explain where I landed, I need to go back further than ten weeks.

For the last couple of years I’ve had moments of professional sadness. When I was young, I was the kid who studied for fun, hacked on projects all evening, made Debian packages for weird software I liked, combined and recombined things just to see what would happen. Passion for technology was my whole self-image. Somewhere along the way that dimmed. I talked to people about it, wondered if it was age, if I was just getting slower, if I couldn’t keep up anymore. I tried to brute force it back. It didn’t really come.

<figure>
    <img src="/images/writing/just-one-more-prompt/1.jpg" alt="A large Factorio factory with a rocket silo in the middle" loading="lazy">
</figure>

What didn’t evaporate was a passion for games. Factorio specifically. Many spare hours, I’d sink into Factorio, and I remember wondering more than once why I didn’t have the same excitement for work as I did for optimising a logistics train network. If I could focus on my hobby projects (including making music) the way I focus on Factorio, I’d finish the hundred things I have sitting half-done.

Now back to the present. Since the Core Infra hackweek in February I’ve been working almost entirely out of a single git repository. For about a week I forced myself to try doing everything through it. I set it up with MCP integrations for Slack, Jira, Mail, Calendar, and code search, and filled it with all the knowledge I could find about the systems I’m responsible for. Something shifted. And I’ll say the honest thing first: I currently enjoy talking to Claude about as much as I enjoyed playing Factorio a month ago. Whenever I have some spare time, I want to Claude something. Work, personal, doesn’t really matter. I open a session. Everything work-related happens in these terminals now.

I think it’s addictive for two specific reasons.

First, things that used to take a lot of concentration now take almost none. You stay at a higher level of abstraction, supervising and steering, instead of holding the full mental model of the details. That assumes you trust the output. My current read: on repetitive tasks, given a proper way to pull and store state, Claude already makes fewer errors than I do.

Second, Claude’s output comes back at unpredictable intervals. You wait an unknown number of seconds, sometimes a couple of minutes. While you wait, your brain gets bored. So you open a second terminal and start a second thing. You have an idea while that’s running, open a third. Before you know it there are seven sessions open and you’re switching between all of them. For me this is perfect, because I’m quite hyperactive, and the real problem with my focus isn’t that I can’t do one thing. It’s that my brain gets bored waiting and wanders off. Multiple Claude sessions returning at random intervals is basically a purpose-built entertainment system for the kind of brain that gets bored in a single-threaded workflow. It is hard to stop. “Just one more prompt” is a recurring thought.

The output is real. In the last weeks I’ve moved through a lot: cleanup work on edge-config and fringe, presentations, graphical things, analysis, documentation, tooling, ad-hoc research, big migrations and rewrites. The results keep surprising me upward, not downward.

Here’s the catch. I am completely exhausted after a few hours of this. End of day I can barely function. I try to step away, play with my kid, the dog, touch grass, go for a walk. But I can feel I’m hitting the limit of my mental capacity, and I’m watching closely to make sure it doesn’t start affecting my sleep, or that I don’t start dreaming about prompting. So I’m in a weird superposition again: on one hand, I’m more excited about technology than I’ve been in years, and every idea I have I can realise in the next open terminal. On the other hand, doing seven things at once for eight hours is exactly how people burn out. That’s a new thing to calibrate for. Just because you can do everything doesn’t mean you should do everything at once. Prioritisation matters more now, not less.

On the mechanical side, for anyone curious: I have sessions per system inside Spotify, I rename them so I can resume them later, I have shell aliases to pull them back up, and I mostly work out of one big repository. No session manager or any fancy tools, just a terminal, claude, some shell config and MCP servers.

A long time ago I used to meditate once a week for an hour at the Buddhist center in Amsterdam. Very insightful, especially for attention problems and for thinking about happiness in general. I tried to read a book on Buddhism. I didn’t get far, but there was one image from it I’ve never forgotten: the path to enlightenment drawn as a meditation journey, with stages. Don’t take this too seriously, but in the last few weeks I feel a bit like I crossed one of those stage boundaries on the AI side. My eyes opened to possibilities I’d dismissed a few months ago, and somewhere in there I unexpectedly got my passion for technology back. The trade-off is that I’m genuinely mentally exhausted. Not in a bad way, more like a “I ran half a marathon” way. I guess that was what I was looking for? Not sure yet. Let’s see how I feel in a couple of weeks or months :)

<figure>
    <img src="/images/writing/just-one-more-prompt/2.jpg" alt="Drawing of the path of shamatha: a monk, an elephant and a monkey climbing a winding road in stages" loading="lazy">
</figure>
