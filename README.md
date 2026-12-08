<div align="center">

<img src="./assets/header.svg" width="100%" alt="randheimer — systems engineering" />

Kernel drivers, hypervisors, advanced reverse engineering & binary analysis.

[![Profile Views](https://komarev.com/ghpvc/?username=randheimer&color=blueviolet&style=for-the-badge)](https://github.com/randheimer)
[![GitHub followers](https://img.shields.io/github/followers/randheimer?style=for-the-badge&color=blue)](https://github.com/randheimer?tab=followers)
[![GitHub Stars](https://img.shields.io/github/stars/randheimer?style=for-the-badge&color=yellow)](https://github.com/randheimer?tab=repositories)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/randheimer/randheimer/output/github-contribution-grid-snake-dark.svg" />
  <img alt="Contribution graph snake" src="https://raw.githubusercontent.com/randheimer/randheimer/output/github-contribution-grid-snake.svg" />
</picture>

</div>

---

## About

**`about.go`**

```go
package main

import "fmt"

type Stack struct {
	Kernel     []string
	Offensive  []string
	Reverse    []string
	Protectors []string
	Tools      []string
}

type Engineer struct {
	Name      string
	Role      string
	Stack     Stack
	Languages []string
}

func (e *Engineer) Introduce() string {
	return fmt.Sprintf("%s, %s", e.Name, e.Role)
}

func main() {
	dev := &Engineer{
		Name: "randheimer",
		Role: "Systems Engineer",
		Stack: Stack{
			Kernel:     []string{"Windows Drivers", "Hypervisors", "Custom OS"},
			Offensive:  []string{"Lua Obfuscation", "Enterprise Obfuscation", "Memory Encryption"},
			Reverse: []string{
				"Advanced IDA Pro", "Static & Dynamic Analysis",
				"Binary Analysis", "Hooking", "Anti-Debug Bypass",
				"Obfuscated & Virtualized Binaries",
			},
			Protectors: []string{
				"VMProtect (VMP)", "Themida",
				"Custom VMProtect Variants", "Custom Binary Protectors",
			},
			Tools: []string{
				"IDA Pro", "KaizerIDE", "PDF-Fusion",
				"Game Tools", "System Utilities",
			},
		},
		Languages: []string{"C++", "Rust", "Go", "C", "Assembly", "Lua", "Python", "JavaScript"},
	}

	fmt.Println(dev.Introduce())
}
```


---

## Featured projects

<!-- projects:start -->
| Project | Language | Stars |
| --- | --- | ---: |
| [RamCleaner](https://github.com/randheimer/RamCleaner) | Go | 2 |
| [neon-strike](https://github.com/randheimer/neon-strike) | TypeScript | 0 |
| [ida-stringdecrypt](https://github.com/randheimer/ida-stringdecrypt) | Python | 0 |
| [PDF-Fusion](https://github.com/randheimer/PDF-Fusion) | Python | 0 |
| [anticheat-mechanisms-explained](https://github.com/randheimer/anticheat-mechanisms-explained) | — | 0 |
| [adguard](https://github.com/randheimer/adguard) | — | 0 |
<!-- projects:end -->

[All public repositories](https://github.com/randheimer?tab=repositories)

---

## GitHub stats

<div align="center">
  <img width="49%" src="./assets/stats.svg" alt="Public GitHub statistics" />
  <img width="49%" src="./assets/languages.svg" alt="Languages by public repository code size" />
  <img width="100%" src="./assets/activity.svg" alt="Recently updated public repositories" />
</div>

<sub>Public repository data · refreshed every 6 hours by GitHub Actions · [GitHub activity](https://github.com/randheimer?tab=overview)</sub>

---

<div align="center">

### 💭 *"We are Anonymous. We are Legion. We do not forgive. We do not forget. Expect us."*

*Anonymous*



</div>
