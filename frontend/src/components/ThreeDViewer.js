import React, { Suspense, useMemo } from "react";
import { Canvas } from "@react-three/fiber";
import { OrbitControls } from "@react-three/drei";

function RectangularPrism({ length, width, height }) {
  const scale = useMemo(() => [length, height, width], [length, height, width]);
  return (
    <mesh scale={scale}>
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial color="#22d3ee" />
    </mesh>
  );
}

function Cylinder({ radius, height }) {
  return (
    <mesh>
      <cylinderGeometry args={[radius, radius, height, 36]} />
      <meshStandardMaterial color="#60a5fa" />
    </mesh>
  );
}

export default function ThreeDViewer({ selection }) {
  const { shape, params } = selection;

  return (
    <div className="viewer">
      <Canvas camera={{ position: [4, 3, 6], fov: 50 }}>
        <color attach="background" args={[0.04, 0.06, 0.12]} />
        <ambientLight intensity={0.5} />
        <directionalLight position={[5, 8, 2]} intensity={1.2} />
        <Suspense>
          {shape === "rectangular" && (
            <RectangularPrism {...params} />
          )}
          {shape === "cylinder" && <Cylinder {...params} />}
        </Suspense>
        <gridHelper args={[20, 20, "#334155", "#1f2937"]} />
        <OrbitControls />
      </Canvas>
    </div>
  );
}


