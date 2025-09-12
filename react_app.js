import React, { useState } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";
import { motion } from "framer-motion";
import { PieChart, Pie, Cell } from "recharts";

const pokemonData = [
  { name: "Pikachu", type: "Electric", hp: 35, attack: 55, defense: 40 },
  { name: "Charmander", type: "Fire", hp: 39, attack: 52, defense: 43 },
  { name: "Squirtle", type: "Water", hp: 44, attack: 48, defense: 65 },
  { name: "Bulbasaur", type: "Grass", hp: 45, attack: 49, defense: 49 },
];

const COLORS = ["#FF6B6B", "#4D96FF"]; // Very separate colors for compare radial

export default function Dashboard() {
  const [selectedType, setSelectedType] = useState("All");
  const [compareSelection, setCompareSelection] = useState([]);

  const types = ["All", ...new Set(pokemonData.map((p) => p.type))];

  const filteredData =
    selectedType === "All"
      ? pokemonData
      : pokemonData.filter((p) => p.type === selectedType);

  const handleCompareChange = (pokemon) => {
    setCompareSelection((prev) =>
      prev.includes(pokemon)
        ? prev.filter((p) => p !== pokemon)
        : prev.length < 2
        ? [...prev, pokemon]
        : prev
    );
  };

  const compareData = pokemonData.filter((p) => compareSelection.includes(p.name));

  return (
    <div className="flex h-screen">
      {/* Sidebar */}
      <aside className="w-1/5 bg-gray-100 p-4 border-r overflow-y-auto">
        <h2 className="font-bold mb-2">Filter by Type</h2>
        {types.map((type) => (
          <button
            key={type}
            className={`block w-full text-left px-3 py-2 mb-2 rounded-lg ${
              selectedType === type ? "bg-blue-500 text-white" : "bg-white"
            }`}
            onClick={() => setSelectedType(type)}
          >
            {type}
          </button>
        ))}
      </aside>

      {/* Main Content */}
      <main className="flex-1 p-6 space-y-6 overflow-y-auto">
        {/* Table */}
        <Card>
          <CardContent>
            <h2 className="text-xl font-bold mb-4">Pokémon Table</h2>
            <table className="w-full border">
              <thead>
                <tr className="bg-gray-200">
                  <th className="border px-2 py-1">Name</th>
                  <th className="border px-2 py-1">Type</th>
                  <th className="border px-2 py-1">HP</th>
                  <th className="border px-2 py-1">Attack</th>
                  <th className="border px-2 py-1">Defense</th>
                  <th className="border px-2 py-1">Compare</th>
                </tr>
              </thead>
              <tbody>
                {filteredData.map((pokemon) => (
                  <tr key={pokemon.name}>
                    <td className="border px-2 py-1">{pokemon.name}</td>
                    <td className="border px-2 py-1">{pokemon.type}</td>
                    <td className="border px-2 py-1">{pokemon.hp}</td>
                    <td className="border px-2 py-1">{pokemon.attack}</td>
                    <td className="border px-2 py-1">{pokemon.defense}</td>
                    <td className="border px-2 py-1 text-center">
                      <input
                        type="checkbox"
                        checked={compareSelection.includes(pokemon.name)}
                        onChange={() => handleCompareChange(pokemon.name)}
                      />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </CardContent>
        </Card>

        {/* Bar Chart */}
        <Card>
          <CardContent>
            <h2 className="text-xl font-bold mb-4">Attack by Pokémon</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={filteredData}>
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="attack" fill="#82ca9d" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Compare Section (Independent of filters) */}
        <Card>
          <CardContent>
            <h2 className="text-xl font-bold mb-4">Compare Pokémon</h2>
            {compareData.length === 2 ? (
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  {compareData.map((pokemon, idx) => (
                    <Pie
                      key={pokemon.name}
                      data={[
                        { name: "HP", value: pokemon.hp },
                        { name: "Attack", value: pokemon.attack },
                        { name: "Defense", value: pokemon.defense },
                      ]}
                      dataKey="value"
                      nameKey="name"
                      cx={idx === 0 ? "30%" : "70%"}
                      cy="50%"
                      outerRadius={80}
                      fill={COLORS[idx]}
                      label
                    >
                      {[
                        { name: "HP", value: pokemon.hp },
                        { name: "Attack", value: pokemon.attack },
                        { name: "Defense", value: pokemon.defense },
                      ].map((entry, i) => (
                        <Cell key={`cell-${i}`} fill={COLORS[idx]} />
                      ))}
                    </Pie>
                  ))}
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <p>Select 2 Pokémon from the table above to compare.</p>
            )}
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
