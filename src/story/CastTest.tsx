import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {Character, type CharProps} from './Character';

// A lineup for checking the character kit by eye (not used in videos).
const people: (Omit<CharProps, 't'> & {x: number})[] = [
  {x: 170, look: {hair: 'side', glasses: true, outfit: 'leather', skin: '#f0cfa6'}, action: 'eat', prop: 'burger', face: 'happy'},
  {x: 470, look: {hair: 'curly', glasses: true, outfit: 'shirt', color: '#9db7d6', hairColor: '#4a3426'}, action: 'drink', prop: 'mug', face: 'neutral'},
  {x: 770, look: {hair: 'bald', outfit: 'suit', tie: '#2f6db5', hairColor: '#6b5a4c'}, action: 'phone', prop: 'phone', face: 'smug', talking: true},
  {x: 1070, look: {hair: 'long', outfit: 'dress', color: '#a8443d', hairColor: '#3a2a22'}, action: 'type', face: 'determined'},
  {x: 1370, look: {hair: 'swoop', outfit: 'suit', tie: '#c7a23a', hairColor: '#e2c27a'}, action: 'walk', face: 'neutral'},
  {x: 1670, look: {hair: 'short', outfit: 'apron', color: '#d8d8d8', height: 0.75, skin: '#e8c29b'}, action: 'wash', face: 'worried'},
];

export const CastTest: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  return (
    <AbsoluteFill style={{background: '#cfd3d6'}}>
      <svg viewBox="0 0 1920 1080" width={1920} height={1080}>
        <rect y={760} width={1920} height={320} fill="#9a9d9f" />
        {people.map((p, i) => (
          <g key={i} transform={`translate(${p.x} 900)`}>
            <Character {...p} t={t} seed={i * 1.7} />
          </g>
        ))}
      </svg>
    </AbsoluteFill>
  );
};
