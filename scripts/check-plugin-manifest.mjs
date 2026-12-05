#!/usr/bin/env node
// Validate installable entry points without executing any skill or hook.
import assert from "node:assert/strict";
import { readFileSync, realpathSync, statSync } from "node:fs";
import { dirname, isAbsolute, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const root = realpathSync(resolve(dirname(fileURLToPath(import.meta.url)), ".."));
const readJson = (path) => JSON.parse(readFileSync(resolve(root, path), "utf8"));
const pkg = readJson("package.json");
const plugin = readJson(".claude-plugin/plugin.json");
const marketplace = readJson(".claude-plugin/marketplace.json");

assert.equal(plugin.name, pkg.name, "Package and plugin names must agree");
assert.equal(plugin.version, pkg.version, "Package and plugin versions must agree");
assert.ok(Array.isArray(plugin.skills) && plugin.skills.length > 0, "Skills must be listed");
assert.equal(new Set(plugin.skills).size, plugin.skills.length, "Duplicate skill entry");

for (const entry of plugin.skills) {
  assert.ok(typeof entry === "string" && entry.startsWith("./skills/"), "Invalid skill path");
  const skillFile = realpathSync(resolve(root, entry, "SKILL.md"));
  const rel = relative(root, skillFile);
  assert.ok(!isAbsolute(rel) && rel !== ".." && !rel.startsWith(`..${sep}`), "Skill escapes repository");
  assert.ok(statSync(skillFile).isFile(), `Missing skill file: ${entry}`);
}

const localPlugins = marketplace.plugins.filter((entry) => entry.name === plugin.name);
assert.equal(localPlugins.length, 1, "Marketplace must contain the local plugin once");
assert.equal(localPlugins[0].source, "./", "Marketplace must point to the local plugin");
console.log(`Validated ${plugin.skills.length} skill entry points and marketplace metadata`);
