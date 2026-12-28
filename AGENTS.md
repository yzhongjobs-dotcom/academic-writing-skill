# 每次修改 skill 的准则（作者要求，先读）

目标：已有想法、证明和实验时，skill 能尽量自主写出逻辑、内容和表达都达到顶刊水平的论文，作者只需少量修改；换一篇论文同样适用。每次修改都是为了更接近这个目标，而不是消除某一次的错误。

1. **先从目标想起。** 问自己：假如今天带着已有的全部经验重新设计这一部分，它应该是什么样？先独立回答，再与现有内容对照。
2. **找根因。** 一次写得不好，先分清是材料不足、没有按已有指导做、指导本身含混，还是整体结构让错误的写法更自然。几个问题同出一处，就改那一处；现有内容已经足够，就不改。
3. **融入并重写，不打补丁。** 把新的理解并入它所属的那部分，连同旧内容重写成一套自洽的指导。不在旧规则后面追加例外、限定、禁令或只针对某一次错误的条目。
4. **保留好的内容。** 已被证明有效的经验、作者确认过的要求和范文不能在重写中丢失；重复的合并，失效的删除。
5. **写成正面的做法。** 说明好的论文怎样写、为什么这样写，依据来自多篇顶刊的共同做法，不来自单独一篇，也不来自个人偏好。
6. **用实际写作验收。** 用没见过的论文比较修改前后写出的稿子，也检查原来写得好的地方是否变差。确有改善才保留，否则撤回。
7. **改完通读。** 把改动处和相关部分连起来读一遍，应像一次写成的，看不出修补的痕迹。

详细方法参考 top-researcher-skill 仓库的 `docs/maintenance.md`。本准则只供维护 skill 时使用，不写进 skill 正文。

# 机器人与控制论文写作 skill 的位置

- `skill-candidate/` 中是新结构：`robotics-paper-writing/`（入口 `SKILL.md`，各部分指导在 `sections/`，范例在 `examples/`），`nature-writing`、`nature-polishing`、`nature-shared` 是不含机器人内容的通用基座。新结构的摘要 v9 已通过比较，四个文件夹已安装到本机 `~/.claude/skills/`；以后每次通过比较后四个文件夹一起安装，安装后两处须一致。上一个通过的旧结构版本是 v6（提交 5b60634）。
- 继续优化时，先读 `云端协作/` 中的四个文件，再读 `优化交接_20261210/自主优化闭环.md`。

# Project synchronization

The user has authorized uploading this project's files to `https://github.com/yzhongjobs-dotcom/academic-writing-skill`.

After completing any change to files in this project, commit and push the changed project files to `origin/main` before reporting completion. Run `./sync.ps1 -Message "<concise change summary>"` from the project root, then verify that the local branch is clean and matches `origin/main`. If a push fails, report the failure and do not claim that synchronization succeeded.

This instruction applies to changes made by Codex in this project. Do not include files outside this project or credentials in a commit.

# Robotics Introduction author inputs

When preparing a new robotics Introduction session, freeze the current project-root `核心要求.txt`, `我自己的经验和做法.txt`, `引言写作方法.txt`, and `current-author-adjustment.txt` as the normal author inputs. Copy the project-root `current-author-adjustment.txt` into the new record and its `inputs/current-author-adjustment.txt`; it supplies the current override. Use fresh hashes for these author inputs. Historical author overrides, frozen author requirements, outputs and diagnoses remain audit records and must not supply the new session's current requirements. Reuse confirmed scientific inputs as authorized. This instruction changes only robotics Introduction input preparation, not the executor or other sections.
