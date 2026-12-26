---
title: "Thirteen years of talking to PLCs I don't own"
date: 2026-12-26 07:30:00 +0000
description: "Twelve slow years, one fast one, and the question it raised: if an AI writes the code, how do I know it is right?"
tags: [Python, PLC, AI, Lean]
image: /images/writing/thirteen-years-of-talking-to-plcs-i-dont-own/share.jpg
image_width: 1200
image_height: 630
image_alt: "Thirteen years of talking to PLCs I don't own. A bar chart of commits per year: low bars from 2013 to 2025 and one very tall one for 2026."
---

In October 2013 I made a small Python wrapper around somebody else’s C library, so that a Python program could talk to the machines of an oil terminal in Rotterdam. Today python-snap7 is downloaded about 160,000 times a month. It no longer wraps anything, it has a sibling that speaks Siemens’ newer protocol, and there are ports in C, Go, Rust, Java, C# and TypeScript.

I have never owned a PLC.

Almost everything on that list is from the last twelve months. This is the story of twelve slow years and one fast one, and of the question the fast one forced on me: if an AI writes most of the code, how do I know it is right?

<aside class="post-box">
<img src="/images/writing/thirteen-years-of-talking-to-plcs-i-dont-own/s7-300.jpg" width="1280" height="795" alt="A Siemens S7-300 PLC with three input/output modules, mounted in a cabinet">
<div>
<p class="post-box-title">What is a PLC?</p>
<p>A PLC, a programmable logic controller, is a small, rugged computer that runs a machine. Think of a super reliable Raspberry Pi in an electrical cabinet.</p>
<p>It repeats the same loop many times a second: read the sensors, run the program, switch the motors, pumps and valves.</p>
<p>You find them in bottling lines, elevators, power plants, water treatment and car factories. Other software talks to a PLC to show what the machine is doing, log it, or change a setting. python-snap7 is a library for writing that other software.</p>
<p class="post-box-credit">A Siemens S7-300 in its cabinet. <a href="https://commons.wikimedia.org/wiki/File:S7300.JPG">Photo</a>: Ulli1105, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/2.5">CC BY-SA 2.5</a>.</p>
</div>
</aside>

## An oil terminal in Rotterdam

Stephan Preeker was writing new control software for an edible oil terminal in Rotterdam. Picture silos full of canola and olive oil that have to be pumped, heated and kept at the right pressure. His software was in Python, the hardware was Siemens, and Siemens never published the protocol its S7 controllers speak. Getting the two to talk was painful. Then he found [Snap7](https://snap7.sourceforge.net/), a C++ library by Davide Nardella, who had worked out the S7 protocol and given the result away. Stephan needed it in Python and asked me to help.

I looked at Cython, Boost.Python, SWIG and CFFI. While building a Debian package for Snap7, because I can’t help myself, I noticed that the C++ was only a thin layer over plain C functions. That meant we could use `ctypes` and compile nothing. The [first commit](https://github.com/gijzelaerr/python-snap7/commit/894f7ac8de4999993da0c88cf57cd62f23f19e5d) is from 9 October 2013. Two days later Stephan sent his first client code, and on 9 November we released 0.1.

Snap7 also came with a gift: a server that pretends to be a PLC. We could write and test everything against it, and so could anyone who wanted to contribute. That emulator is the reason I could maintain this library for so long without the hardware.

The terminal eventually stopped the software project. The library was already open source under the MIT license, so the work didn’t go to waste. We left it on GitHub and hoped somebody might hire us to improve it.

Nobody did. They sent pull requests instead.

## My Python playground

Contributions came in from Germany, Argentina, India and many other places. GitHub now counts more than 60 contributors. For me the library became something else as well: the project where I tried out whatever was new in Python. It was small enough to change in an evening and used enough that mistakes got noticed.

| Year | What I tried | What it did for python-snap7 |
| --- | --- | --- |
| 2013 | `ctypes`, Travis CI | No compiler needed, automatic tests from the first month |
| 2014 | Python 3, tox, Docker | Python 3 support in 0.3 |
| 2020 | f-strings, asyncio, GitHub Actions | First async-friendly calls, Travis retired |
| 2021 | Type annotations, wheels | 1.0 drops Python 2, 1.1 ships binary wheels, ARM included |
| 2023 | `pyproject.toml`, pre-commit, Ruff | One place for project metadata, one command for all checks |
| 2025 | uv | Faster CI and locked dependencies |
| 2026 | Native asyncio | A real `AsyncClient` in 3.1 |

I did not do all of this alone. The first asyncio work and the type annotations came largely from Fabian Beitler, and the wheel builds from nikteliy.

Wheels made the biggest difference to users. About 80% of the questions I got were about installation: download Snap7, find the DLL, drag it into a Windows system folder. With a wheel, the library was simply inside the package.

It was also a great business card. People from mining and car manufacturing invited me over because they used it. It helped in my interviews at Spotify. A supply chain risk manager at NASA once emailed me to ask where my contributors came from. I had to answer that I don’t check passports, I read the code.

And then there is Stuxnet, the worm that sabotaged Iran’s uranium centrifuges by reprogramming Siemens S7 PLCs. The morning before a talk I was reading an [article about a modern version](https://www.linkedin.com/pulse/siemens-s7-exploit-son-stuxnet-vikram-verma-9jk2c/) of that attack, and found that its author was explaining it with my library.

As for money, I put up a sponsor button. It brought in about 20 dollars in ten years.

## “It’s sort of done”

In July 2024 I sat down for two days, solved all the open bugs and released 2.0. In October I gave a talk at PyConZA in Cape Town, [Maintaining a PLC communication library called python-snap7 without owning a PLC](https://www.youtube.com/watch?v=Di3j8ZsHxTY). I told the audience I felt like a kid at Christmas who had eaten all the candy and had nothing left for next week.

One of my last slides asked what could come next:

- Rewrite Snap7 in Rust?
- A native Python implementation, and drop Snap7?
- Reverse engineer S7CommPlus?
- Port to MicroPython?

Each of them looked like far too much work for a hobby project. Two years later, only MicroPython is still open.

## Then came the AI

In September 2025 I opened a pull request called [“Pure native python snap7”](https://github.com/gijzelaerr/python-snap7/pull/569). With Claude Code I rebuilt the whole S7 stack in Python: the framing, the protocol, the client, the server emulator. It was merged in February 2026 and touched 54 files, with about 10,000 lines added and 3,200 removed. A test mapped all 113 functions of the Snap7 C library to a Python method, so for the first time I could say the API was complete.

[Version 3.0](https://github.com/gijzelaerr/python-snap7/releases/tag/3.0.0) came out on 18 March 2026 without Snap7 inside. There was no compiled library left at all, not even one hidden inside the wheel. In 2013 I was happy that there was nothing to compile. It took twelve and a half years to get to nothing compiled at all.

<figure class="post-chart">
<p class="post-chart-title">More than half of all python-snap7 commits are from 2026</p>
<svg viewBox="0 0 640 300" role="img" aria-label="Bar chart of python-snap7 commits per year. 2013: 70, then between 3 and 57 a year until 2025, and 429 in 2026.">
<rect x="6.9" y="233.2" width="32.0" height="40.8"/><text x="22.9" y="226.2">70</text><text class="yr" x="22.9" y="294">2013</text>
<rect x="52.6" y="240.8" width="32.0" height="33.2"/><text x="68.6" y="233.8">57</text><text class="yr" x="68.6" y="294">2014</text>
<rect x="98.3" y="254.8" width="32.0" height="19.2"/><text x="114.3" y="247.8">33</text><text class="yr" x="114.3" y="294">2015</text>
<rect x="144.0" y="272.0" width="32.0" height="2.0"/><text x="160.0" y="265.0">3</text><text class="yr" x="160.0" y="294">2016</text>
<rect x="189.7" y="260.6" width="32.0" height="13.4"/><text x="205.7" y="253.6">23</text><text class="yr" x="205.7" y="294">2017</text>
<rect x="235.4" y="266.4" width="32.0" height="7.6"/><text x="251.4" y="259.4">13</text><text class="yr" x="251.4" y="294">2018</text>
<rect x="281.1" y="269.9" width="32.0" height="4.1"/><text x="297.1" y="262.9">7</text><text class="yr" x="297.1" y="294">2019</text>
<rect x="326.9" y="254.2" width="32.0" height="19.8"/><text x="342.9" y="247.2">34</text><text class="yr" x="342.9" y="294">2020</text>
<rect x="372.6" y="249.5" width="32.0" height="24.5"/><text x="388.6" y="242.5">42</text><text class="yr" x="388.6" y="294">2021</text>
<rect x="418.3" y="260.0" width="32.0" height="14.0"/><text x="434.3" y="253.0">24</text><text class="yr" x="434.3" y="294">2022</text>
<rect x="464.0" y="267.6" width="32.0" height="6.4"/><text x="480.0" y="260.6">11</text><text class="yr" x="480.0" y="294">2023</text>
<rect x="509.7" y="254.2" width="32.0" height="19.8"/><text x="525.7" y="247.2">34</text><text class="yr" x="525.7" y="294">2024</text>
<rect x="555.4" y="269.9" width="32.0" height="4.1"/><text x="571.4" y="262.9">7</text><text class="yr" x="571.4" y="294">2025</text>
<rect x="601.1" y="24.0" width="32.0" height="250.0" class="hot"/><text x="617.1" y="17.0">429</text><text class="yr" x="617.1" y="294">2026</text>
</svg>
<figcaption>Commits per year, 429 of 787 in 2026. From the git history of the master branch, 26 December 2026. 56 of the 2026 commits are automatic dependency updates.</figcaption>
</figure>

I no longer type most of the code. I describe what I want, often by voice, and I steer and decide. I [wrote about working this way](https://gijsmolenaar.substack.com/p/just-one-more-prompt) in April.

When I write “we” from here on, I mean me, the AI agents and whoever was contributing that week.

## The protocol that was out of reach

Newer Siemens controllers, the S7-1200 and S7-1500, prefer another protocol: S7CommPlus. Classic S7 finds a value by its position, such as data block 1, byte 0, so you need the engineer’s layout to know what is there. S7CommPlus gives access to variables by name. Depending on the firmware it is protected by a cryptographic handshake or by TLS. Classic S7 only works on those controllers if somebody switches on a legacy setting. For years the answer to “does it work on my S7-1500?” was “sort of”.

We did not start from zero. The GitHub user thomas-v2 had published [S7CommPlusDriver](https://github.com/thomas-v2/S7CommPlusDriver) for .NET, and [HarpoS7](https://github.com/bonk-dev/HarpoS7) had worked out the handshake of the older firmware. But parts of that work were big blobs, close to unreadable for a person. What changed is that an AI could read them: Codex was able to make sense of the blobs. From there we could rebuild it all in readable Python, and find out where real controllers behave differently.

The first S7CommPlus code landed in python-snap7 in March 2026. In September it became its own package, [s7commplus](https://github.com/gijzelaerr/s7commplus-python), and it reached version 0.11 on 25 December. It reads and writes variables by name, browses the PLC, and handles subscriptions, alarms, passwords and TLS.

This part was a community effort. sullibar, Brunno Vanelli, tsunkyics95, Alessandro Rinaldi, tommasofaedo and others wrote code. People with real hardware ran test scripts and sent us recordings of their network traffic. I still don’t own a PLC, but now I can borrow a few.

One user gave us remote access to a lab with a whole rack of controllers, and allowed Claude to test on them. Claude connects over a VPN, runs our libraries against the real hardware, and compares what comes back.

We run those tests inside a virtual machine. An AI agent reads a lot of text that other people wrote, such as issues, network captures and web pages, and any of it could hide malicious instructions. If such an injection ever works, the VM is there to keep it away from the rest of my computer.

One of the lab controllers kept us busy in the week before Christmas. An S7-1200 with firmware 4.0 accepted our handshake and then dropped the connection at the first real request. The cause was a single detail: this firmware signs messages with a different key than its successors do. A capture from a user’s working session led us to it, and [the fix](https://github.com/gijzelaerr/s7commplus-python/pull/335) was merged on 22 December.

## Who checks the AI?

Writing code has become cheap. Knowing that it is right has not, and this code talks to machines that move things. Tests help, but a test only covers the case you thought of. So in September 2026 I started to write the protocol down in a form where a computer can check the reasoning.

### Lean: proving things about bytes

[Lean](https://lean-lang.org/) is a programming language and a proof checker in one. You write a function, you write a claim about it, and you write a proof. If a step in the proof is wrong, it doesn’t compile. This is a real one from [s7-lean](https://github.com/gijzelaerr/s7-lean), about the outermost layer of an S7 packet:

```lean
theorem decode_encode (frame : Frame) (packet : ByteArray)
    (hmin : minFrameSize ≤ headerSize + frame.payload.size)
    (hsize : headerSize + frame.payload.size ≤ maxFrameSize)
    (hencode : encode frame = .ok packet) :
    decode packet = .ok frame
```

In words: take any frame of a legal size, encode it, decode the result, and you get the same frame back. That holds for every possible frame, where a test would try a few hundred.

There are two Lean projects now, [s7-lean](https://github.com/gijzelaerr/s7-lean) for classic S7 and [s7commplus-lean](https://github.com/gijzelaerr/s7commplus-lean) for the new protocol. Together they are about 68,000 lines with more than 1,800 theorems, and no unfinished proofs. They show, for example, that a large read is cut into pieces without gaps or overlap, and that malformed bytes from the network are refused.

The AI makes this affordable, because proofs are tedious to write. The proof checker makes the AI’s proofs trustworthy, because it can’t be talked into accepting a wrong one. What it can’t check is whether the claims say the right thing. That still needs a human.

Writing the model also turned up real bugs. A tag is the address of a value, and one such as `DB1.DBX0.0:BOOL[8]` means eight bits packed into one byte. python-snap7 treated it as eight bytes, so [writing it erased the neighbouring values](https://github.com/gijzelaerr/python-snap7/pull/1043).

### TLA+: proving things about time

Lean is good at bytes. It is less convenient for questions about timing: two tasks share a connection, a cable is pulled halfway through a write, a key changes while a message is on its way. For that we use [TLA+](https://lamport.azurewebsites.net/tla/tla.html). You describe the possible steps of a system, and a model checker tries every order in which they can happen, within the limits you set.

Here is what it found in python-snap7:

1. You write a value. The PLC stores it, but the connection drops before the confirmation arrives.
2. Somebody else writes a newer value to the same place.
3. Your client reconnects, sends your write again, and reports success.

The newer value is gone and nobody knows. I would never have written a test for that. Now the client raises an error and tells you the outcome is unknown ([the fix](https://github.com/gijzelaerr/python-snap7/pull/1044)). We wrote nine such models across the two Python libraries. They led to eight bugs, four in each, and all eight are fixed.

### What is not proved

The proofs are about the Lean model. The Python code is not proved. It is tested against the model, with thousands of generated cases and with fuzzers that feed both sides the same garbage and compare the answers. The cryptography is checked against known answers only. And no proof can tell you what a Siemens firmware will do. For that you need the real thing.

And I should be honest about my own part: I didn’t read any of it. Not the code the AI wrote, and not the claims in Lean. What I rely on is that the proofs, the generated cases, the emulators and the real controllers all have to agree. That catches a lot, but it is not the same as a person who has read every line, so treat it accordingly.

## Twelve ports in eight days

Once the Lean model existed, we could do something else with it: let it generate an answer sheet. For each kind of message it lists input bytes and what a correct decoder must say about them, including “refuse this”. The sheet for classic S7 has 11,324 cases, the one for S7CommPlus 11,093. They are plain JSON, so any language can use them.

That turned porting into a well-defined job. An AI agent gets the Python library, the Lean model and the answer sheet, and it is finished when every case passes on Linux and Windows and the client works against the Python emulator.

On 14 December 2026 we started with S7CommPlus in C, Go, Rust and Java. All four had a 0.1.0 release the next day. A week later C# and TypeScript followed, along with classic S7 in all six languages. That makes twelve libraries in eight days, about 215,000 lines including tests.

The ports are young. They have only read from real controllers, not written to them, and not all of them are in their package registries yet. Please don’t connect them to a factory this afternoon.

| Language | Classic S7 | S7CommPlus |
| --- | --- | --- |
| Python | [python-snap7](https://github.com/gijzelaerr/python-snap7) | [s7commplus-python](https://github.com/gijzelaerr/s7commplus-python) |
| C and C++ | [s7-c](https://github.com/gijzelaerr/s7-c) | [s7commplus-c](https://github.com/gijzelaerr/s7commplus-c) |
| Go | [s7-go](https://github.com/gijzelaerr/s7-go) | [s7commplus-go](https://github.com/gijzelaerr/s7commplus-go) |
| Rust | [s7-rust](https://github.com/gijzelaerr/s7-rust) | [s7commplus-rust](https://github.com/gijzelaerr/s7commplus-rust) |
| Java | [s7-java](https://github.com/gijzelaerr/s7-java) | [s7commplus-java](https://github.com/gijzelaerr/s7commplus-java) |
| C# | [s7-dotnet](https://github.com/gijzelaerr/s7-dotnet) | [s7commplus-dotnet](https://github.com/gijzelaerr/s7commplus-dotnet) |
| TypeScript | [s7-node](https://github.com/gijzelaerr/s7-node) | [s7commplus-node](https://github.com/gijzelaerr/s7commplus-node) |

Then we pointed them at the borrowed rack of real controllers, reading only. The S7CommPlus ports read the same values as the Python library, and the six classic ports agreed with each other and with the client built into s7-lean wherever classic access was switched on.

The runs also showed why you still need hardware. All six S7CommPlus ports missed the same 143 variables of a motion control object that Python did list. The answer sheet had no case for it, so every port passed and every port was wrong. That is fixed too.

## What the slow years bought

For twelve years the limit of this project was my spare time. That limit is mostly gone, and what replaced it is a different question: how do you know it is right? For us the answer is a stack. Proofs cover the model, the model checks the code, emulators check the conversation, and real controllers check all of us.

It also needed the slow years. The emulator, the test suite and the people who show up with a capture from a machine I will never see all came from before. The AI made that foundation worth a lot more, but it did not lay it.

Thank you to Stephan for asking, to Davide Nardella for Snap7, and to everyone who sent a patch, a bug report or a capture.

If you have a Siemens PLC on a test bench, that is still the most valuable thing you can bring. Run [python-snap7](https://github.com/gijzelaerr/python-snap7), [s7commplus](https://github.com/gijzelaerr/s7commplus-python) or one of the ports against it and tell us what happens.

*These are unofficial projects, not affiliated with Siemens. Try them on an isolated test controller first.*

## The numbers

| python-snap7 | October 2024 (my talk) | December 2026 |
| --- | --- | --- |
| Downloads per month | more than 20,000 | about 160,000 |
| GitHub stars | 643 | 891 |

Most downloads come from build servers, so I read the count as a trend and not as a number of users. A few more:

- python-snap7 was downloaded 1.14 million times in the last 180 days. About 89% of that was on Linux, and two thirds on Python 3.12 or 3.13.
- GitHub lists 392 public repositories that depend on it.
- PyPI has 39 releases of it. 16 of those are from 2026.
- s7commplus, three months old, gets about 6,800 downloads a month and has had 13 releases.

## Sources

Numbers are from 26 December 2026 unless noted: [pypistats for python-snap7](https://pypistats.org/packages/python-snap7) and [s7commplus](https://pypistats.org/packages/s7commplus), [PyPI release history](https://pypi.org/project/python-snap7/#history), the git history of the linked repositories, and GitHub’s dependents count from 21 December. The 2024 figures come from the [description of my PyConZA talk](https://www.youtube.com/watch?v=Di3j8ZsHxTY).
