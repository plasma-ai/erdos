"""Validate held source bytes, resolved packages and the recorded Lean checks."""

from __future__ import annotations

import json
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
LEAN = "d024af099ca4bf2c86f649261ebf59565dc8c622"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
CONFIG = ASSETS / "comparator"
NUMBER = "506"
REPO = "rafalwronapl/erdos506-review-package-2026-08-16"
COMMIT = "f647646e77e48c10cf7928d5203214b520537506"
PATHS = ["LICENSE", "formalization"]
SOLUTION = "Erdos506.Canonical"
TARGETS = ["Erdos506.erdos_506"]
ROOT = Path("formalization")
LAKE = "lakefile.toml"
ADD = b'\n[[lean_lib]]\nname = "Challenge"\n'
ARCHIVE = ASSETS / f"erdos_{NUMBER}_formalization.tar.gz"
VERIFIERS = {
    "comparator": {
        "name": "comparator",
        "rev": "1cfc5d8ad183bf65efe7accd0efc175b6b8f25b6",
        "url": "https://github.com/leanprover/comparator.git",
        "packages": [
            {
                "configFile": "lakefile.toml",
                "inherited": False,
                "inputRev": "master",
                "manifestFile": "lake-manifest.json",
                "name": "lean4export",
                "rev": "a3e35a584f59b390667db7269cd37fca8575e4bf",
                "scope": "leanprover",
                "subDir": None,
                "type": "git",
                "url": "https://github.com/leanprover/lean4export",
            },
            {
                "configFile": "lakefile.toml",
                "inherited": False,
                "inputRev": "b7398199245524275543dec6113229c9bb4902e5",
                "manifestFile": "lake-manifest.json",
                "name": "Lean4Checker",
                "rev": "b7398199245524275543dec6113229c9bb4902e5",
                "scope": "leanprover",
                "subDir": None,
                "type": "git",
                "url": "https://github.com/leanprover/lean4checker",
            },
        ],
    },
    "lean4export": {
        "name": "lean4export",
        "rev": "a3e35a584f59b390667db7269cd37fca8575e4bf",
        "url": "https://github.com/leanprover/lean4export.git",
        "packages": [],
    },
}
PINS = [
    {
        "configFile": "lakefile.lean",
        "inherited": False,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "mathlib",
        "rev": "c5ea00351c28e24afc9f0f84379aa41082b1188f",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/mathlib4",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "plausible",
        "rev": "a456461b368b71d2accd95234832cd9c174b5437",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/plausible",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "LeanSearchClient",
        "rev": "c5d5b8fe6e5158def25cd28eb94e4141ad97c843",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/LeanSearchClient",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "importGraph",
        "rev": "515cf9d0c00ece5e661f6de4326a53dedc1e8ea1",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/import-graph",
    },
    {
        "configFile": "lakefile.lean",
        "inherited": True,
        "inputRev": "v0.0.99",
        "manifestFile": "lake-manifest.json",
        "name": "proofwidgets",
        "rev": "a84b3e2475d5c5ab979567b1ad8aea21b764bcf8",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/ProofWidgets4",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "aesop",
        "rev": "558915ae105bfd8074e22d597613d1961822adc2",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/aesop",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "Qq",
        "rev": "a6e6c34c4ef182f83b219a3a5a385f51f44bdc4c",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/quote4",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "batteries",
        "rev": "32dc18cde3684679f3c003de608743b57498c56f",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/batteries",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "Cli",
        "rev": "6b907cf12b2e445ccb7c24bc208ef04a1f39e84c",
        "scope": "leanprover",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover/lean4-cli",
    },
]
MODULES = [
    "Erdos506/Block/Counts.lean",
    "Erdos506/Block/FiveBlockWeightedIncidence.lean",
    "Erdos506/Block/Moments.lean",
    "Erdos506/Block/RelativeLineCapacity.lean",
    "Erdos506/Block/RelativeRows.lean",
    "Erdos506/Block/RelativeTwoTwoCapacity.lean",
    "Erdos506/Block/SignedRows.lean",
    "Erdos506/Block/System.lean",
    "Erdos506/Canonical.lean",
    "Erdos506/Finite/BitVecCounts.lean",
    "Erdos506/Finite/Bonferroni.lean",
    "Erdos506/Finite/CompletePentagonPencil.lean",
    "Erdos506/Finite/FanoBV.lean",
    "Erdos506/Finite/FanoDesign.lean",
    "Erdos506/Finite/FourPentagonFinFourPairLedger.lean",
    "Erdos506/Finite/FourPentagonFiveProfile.lean",
    "Erdos506/Finite/FourPentagonFiveProfileCore.lean",
    "Erdos506/Finite/FourPentagonLedger.lean",
    "Erdos506/Finite/FourPentagonLedgerCore.lean",
    "Erdos506/Finite/FourPentagonLedgerLocal.lean",
    "Erdos506/Finite/FourPentagonLedgerResidualCap.lean",
    "Erdos506/Finite/FourPentagonLedgerResidualEquality.lean",
    "Erdos506/Finite/FourPentagonNormalizer.lean",
    "Erdos506/Finite/FourPentagonProfile.lean",
    "Erdos506/Finite/FourPentagonRowEleven.lean",
    "Erdos506/Finite/FourPentagonRowTen.lean",
    "Erdos506/Finite/FourStarCompleteQuadrangle.lean",
    "Erdos506/Finite/FourStarDegreeProfile.lean",
    "Erdos506/Finite/FourStarLink.lean",
    "Erdos506/Finite/FourStarMotifRelabel.lean",
    "Erdos506/Finite/IncidenceMoments.lean",
    "Erdos506/Finite/KFiveGoldenRows.lean",
    "Erdos506/Finite/KFiveNearOneFactorization.lean",
    "Erdos506/Finite/KFiveNearOneFactorizationOrbit.lean",
    "Erdos506/Finite/KFiveNearOneFactorizationPartition.lean",
    "Erdos506/Finite/KFiveNearOneFactorizationRelabel.lean",
    "Erdos506/Finite/KFivePivotChord.lean",
    "Erdos506/Finite/KSubset.lean",
    "Erdos506/Finite/Packing.lean",
    "Erdos506/Finite/PuncturedPentagon.lean",
    "Erdos506/Finite/RelativeOwner.lean",
    "Erdos506/Finite/SixFiveBV.lean",
    "Erdos506/Finite/SixFiveCanonical.lean",
    "Erdos506/Finite/SixFiveClassification.lean",
    "Erdos506/Finite/SixFiveDesign.lean",
    "Erdos506/Finite/SixFiveEncoding.lean",
    "Erdos506/Finite/SixFiveNormalization.lean",
    "Erdos506/Finite/SixFourGridReconstruction.lean",
    "Erdos506/Finite/SixFourIncidenceMoments.lean",
    "Erdos506/Finite/TetrahedralLinks.lean",
    "Erdos506/Finite/TwoPFourThreeMatching.lean",
    "Erdos506/Finite/UngarSixAllowableSequence.lean",
    "Erdos506/Finite/UngarSixWeightedIntervals.lean",
    "Erdos506/Finite/UniformOwner.lean",
    "Erdos506/Incidence/CellulationParity.lean",
    "Erdos506/Incidence/CellulationTwoColorExcess.lean",
    "Erdos506/Incidence/CompleteQuadrangle.lean",
    "Erdos506/Incidence/CrossBlockCombinatorics.lean",
    "Erdos506/Incidence/DeterminedLineArrangementCensus.lean",
    "Erdos506/Incidence/DeterminedLineProjectiveRealization.lean",
    "Erdos506/Incidence/EvenArrangementPrinciple.lean",
    "Erdos506/Incidence/FiveConicCirclePageBridge.lean",
    "Erdos506/Incidence/FiveConicCyclicNormalForm.lean",
    "Erdos506/Incidence/FiveConicCyclicProjectiveTransport.lean",
    "Erdos506/Incidence/FiveConicMixedPageBridge.lean",
    "Erdos506/Incidence/FiveConicNormalQuadrangle.lean",
    "Erdos506/Incidence/FiveConicNormalSeparator.lean",
    "Erdos506/Incidence/FiveConicNormalSeparatorTransport.lean",
    "Erdos506/Incidence/FiveConicOneSingleTraceRigidity.lean",
    "Erdos506/Incidence/FiveConicProjectiveDiagonalTransport.lean",
    "Erdos506/Incidence/FiveConicProjectiveNormalSeparator.lean",
    "Erdos506/Incidence/FiveConicProjectiveTransport.lean",
    "Erdos506/Incidence/FiveConicRootedCyclicDiagonalRealization.lean",
    "Erdos506/Incidence/FiveConicRootedCyclicFactor.lean",
    "Erdos506/Incidence/FiveConicRootedCyclicMatching.lean",
    "Erdos506/Incidence/FiveConicRootedCyclicMatchingRealization.lean",
    "Erdos506/Incidence/FiveConicRootedCyclicTrace.lean",
    "Erdos506/Incidence/FiveConicTraceActualBridge.lean",
    "Erdos506/Incidence/FiveConicTraceCyclicNormalBridge.lean",
    "Erdos506/Incidence/FiveConicTraceRigidity.lean",
    "Erdos506/Incidence/FiveConicTransportedNormalDiagonals.lean",
    "Erdos506/Incidence/FourStarHarmonicNormal.lean",
    "Erdos506/Incidence/FourStarMotifRelabel.lean",
    "Erdos506/Incidence/FourStarNormalForm.lean",
    "Erdos506/Incidence/FourStarRigidity.lean",
    "Erdos506/Incidence/GoldenAxisDeterminants.lean",
    "Erdos506/Incidence/GoldenAxisProjective.lean",
    "Erdos506/Incidence/InversionHarmonicTransport.lean",
    "Erdos506/Incidence/LabelledFourStripGalleryFinite.lean",
    "Erdos506/Incidence/LangerPrinciple.lean",
    "Erdos506/Incidence/MelchiorCombinatorics.lean",
    "Erdos506/Incidence/MelchiorPrinciple.lean",
    "Erdos506/Incidence/NineLinkPrinciple.lean",
    "Erdos506/Incidence/OrdinaryPrinciples.lean",
    "Erdos506/Incidence/ParameterizedThreeByThreeGridObstruction.lean",
    "Erdos506/Incidence/ParameterizedThreeByThreeGridThreeTransversal.lean",
    "Erdos506/Incidence/ProjectiveChartTransitivity.lean",
    "Erdos506/Incidence/ProjectiveCompletion.lean",
    "Erdos506/Incidence/ProjectiveCoordinates.lean",
    "Erdos506/Incidence/ProjectiveCovectorFrame.lean",
    "Erdos506/Incidence/ProjectiveFiveFrame.lean",
    "Erdos506/Incidence/ProjectiveLineArrangement.lean",
    "Erdos506/Incidence/ProjectiveLineParamTransport.lean",
    "Erdos506/Incidence/ProjectiveRepresentativeIncidence.lean",
    "Erdos506/Incidence/ProjectiveRepresentativeThreeCollinearity.lean",
    "Erdos506/Incidence/ProjectiveThreeLineConcurrency.lean",
    "Erdos506/Incidence/RadicalAxisCrossBlockPrinciple.lean",
    "Erdos506/Incidence/RadicalAxisFiveFiveGeometry.lean",
    "Erdos506/Incidence/RadicalAxisFiveFiveLedger.lean",
    "Erdos506/Incidence/RadicalAxisFourFour.lean",
    "Erdos506/Incidence/RadicalAxisFourFourGeometry.lean",
    "Erdos506/Incidence/RadicalAxisFourFourLedger.lean",
    "Erdos506/Incidence/RealCircleProjectiveParametrization.lean",
    "Erdos506/Incidence/RealConicPencilInvolution.lean",
    "Erdos506/Incidence/RealPlaneArrangementPrinciples.lean",
    "Erdos506/Incidence/RealPlaneEvenArrangementDerivation.lean",
    "Erdos506/Incidence/RealPlaneKellyMoserDualCensus.lean",
    "Erdos506/Incidence/RealPlaneKellyMoserFiniteRangeFinish.lean",
    "Erdos506/Incidence/RealPlaneKellyMoserFiniteSizes.lean",
    "Erdos506/Incidence/RealPlaneLangerApplicationBypass.lean",
    "Erdos506/Incidence/RealPlaneMelchiorDerivation.lean",
    "Erdos506/Incidence/RealProjectiveArrangementEulerFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementFaceThreeFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementFaceThreeMinimalFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementFaces.lean",
    "Erdos506/Incidence/RealProjectiveArrangementGlobalFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserAttachmentExit.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserAttachmentFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserDegreeOneAttachmentFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserDegreeOneExtra.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserDegreeOneMedian.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserDegreeOneOuterSectorFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserFixedChartExit.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserLocalFixedChartExit.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserLowLine.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserOuterFinal.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserOuterFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserOuterReturnClosure.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserOuterSector.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserOuterSectorCanonicalFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserSectorExit.lean",
    "Erdos506/Incidence/RealProjectiveArrangementKellyMoserThreeClauseFinish.lean",
    "Erdos506/Incidence/RealProjectiveArrangementTopology.lean",
    "Erdos506/Incidence/RealProjectiveArrangementWeakKellyFinish.lean",
    "Erdos506/Incidence/RealProjectiveEvenArrangementColorFinish.lean",
    "Erdos506/Incidence/RealProjectiveHarmonic.lean",
    "Erdos506/Incidence/RealProjectiveHarmonicFiveCap.lean",
    "Erdos506/Incidence/RealProjectiveLineCellulation.lean",
    "Erdos506/Incidence/RealProjectiveLineCyclicOrder.lean",
    "Erdos506/Incidence/RealProjectiveLineFrame.lean",
    "Erdos506/Incidence/RealProjectiveLineParameterTopology.lean",
    "Erdos506/Incidence/RealProjectiveLineSuccessor.lean",
    "Erdos506/Incidence/RealProjectiveOrdinaryEdgeTriangle.lean",
    "Erdos506/Incidence/RealProjectiveTriangleCrossingSign.lean",
    "Erdos506/Incidence/RealProjectiveTriangleExit.lean",
    "Erdos506/Incidence/RealThreeByThreeGrid.lean",
    "Erdos506/Incidence/SixCirclePrinciple.lean",
    "Erdos506/Incidence/SixConicActiveSignatureCap.lean",
    "Erdos506/Incidence/SixConicActiveSignatureGeometry.lean",
    "Erdos506/Incidence/SixConicDisjointHostWeight.lean",
    "Erdos506/Incidence/SixConicEightOutsiderLineIncidence.lean",
    "Erdos506/Incidence/SixConicEventCapacity.lean",
    "Erdos506/Incidence/SixConicEventsPrinciple.lean",
    "Erdos506/Incidence/SixConicFourHostWeight.lean",
    "Erdos506/Incidence/SixConicLineIncidenceGeometry.lean",
    "Erdos506/Incidence/SixConicMeetingHostWeight.lean",
    "Erdos506/Incidence/SixConicSignaturesOnHostCap.lean",
    "Erdos506/Incidence/SixConicU17.lean",
    "Erdos506/Incidence/SpannedLines.lean",
    "Erdos506/Incidence/ThreeByThreeProjectiveNormalization.lean",
    "Erdos506/Incidence/UngarSix.lean",
    "Erdos506/Incidence/UngarSixConcyclicSharpCase.lean",
    "Erdos506/Incidence/UngarSixGeneral.lean",
    "Erdos506/Incidence/UngarSixProof.lean",
    "Erdos506/Targets.lean",
    "Erdos506/V1/BlockRows.lean",
    "Erdos506/V1/Carrier.lean",
    "Erdos506/V1/CircleCenterUpper.lean",
    "Erdos506/V1/Deletion.lean",
    "Erdos506/V1/DeletionLineCensus.lean",
    "Erdos506/V1/DirectKelly.lean",
    "Erdos506/V1/Eight.lean",
    "Erdos506/V1/Eleven.lean",
    "Erdos506/V1/ElevenFive.lean",
    "Erdos506/V1/ElevenFiveC39CirclePageAdapter.lean",
    "Erdos506/V1/ElevenFiveC39H28Finish.lean",
    "Erdos506/V1/ElevenFiveC39H28GoldenAxisExtractionFinish.lean",
    "Erdos506/V1/ElevenFiveC39H28GraphTail.lean",
    "Erdos506/V1/ElevenFiveC39H28NeighbourRouter.lean",
    "Erdos506/V1/ElevenFiveC39H28SingletonDoubleCountFinish.lean",
    "Erdos506/V1/ElevenFiveC39H28SingletonOrDisjointFinish.lean",
    "Erdos506/V1/ElevenFiveC39H28ZeroFibrePageCap.lean",
    "Erdos506/V1/ElevenFiveC39H29Finish.lean",
    "Erdos506/V1/ElevenFiveC39H30Finish.lean",
    "Erdos506/V1/ElevenFiveC39HighHostFinish.lean",
    "Erdos506/V1/ElevenFiveC39HostFibreGeometry.lean",
    "Erdos506/V1/ElevenFiveC39HostSaturation.lean",
    "Erdos506/V1/ElevenFiveC39MaximumHostRouter.lean",
    "Erdos506/V1/ElevenFiveC39MixedPageAdapter.lean",
    "Erdos506/V1/ElevenFiveC39OverloadDerivation.lean",
    "Erdos506/V1/ElevenFiveC39SignedRowsFinish.lean",
    "Erdos506/V1/ElevenFiveC39SingletonFront.lean",
    "Erdos506/V1/ElevenFiveC40FinalBetaCap.lean",
    "Erdos506/V1/ElevenFiveC40FinalBetaCapCount.lean",
    "Erdos506/V1/ElevenFiveC40FinalCompleteDispatcher.lean",
    "Erdos506/V1/ElevenFiveC40FinalFourStarBridge.lean",
    "Erdos506/V1/ElevenFiveC40FinalFourteenEightEndpoint.lean",
    "Erdos506/V1/ElevenFiveC40FinalFourteenEightProfile.lean",
    "Erdos506/V1/ElevenFiveC40FinalK31ActualDualEntrance.lean",
    "Erdos506/V1/ElevenFiveC40FinalK31ActualGridTail.lean",
    "Erdos506/V1/ElevenFiveC40FinalK31Finite.lean",
    "Erdos506/V1/ElevenFiveC40FinalPairDefect.lean",
    "Erdos506/V1/ElevenFiveC40FinalRealTail.lean",
    "Erdos506/V1/ElevenFiveC40FinalSevenDefect.lean",
    "Erdos506/V1/ElevenFiveC40FinalSevenDefectEndpoint.lean",
    "Erdos506/V1/ElevenFiveC40FinalSevenDefectProfile.lean",
    "Erdos506/V1/ElevenFiveC40FinalSevenDefectRow.lean",
    "Erdos506/V1/ElevenFiveC40FinalSingletonDispatcher.lean",
    "Erdos506/V1/ElevenFiveC40FinalTwoDefectMoment.lean",
    "Erdos506/V1/ElevenFiveC40FourteenSevenFinal.lean",
    "Erdos506/V1/ElevenFiveC40FourteenSevenH27PageCap.lean",
    "Erdos506/V1/ElevenFiveC40FourteenSevenM39DisjointFinish.lean",
    "Erdos506/V1/ElevenFiveC40FourteenSevenM40NoDisjointFinish.lean",
    "Erdos506/V1/ElevenFiveC40FourteenSevenPageCapFinish.lean",
    "Erdos506/V1/ElevenFiveC40FourteenSevenThreeMatchingRealFinish.lean",
    "Erdos506/V1/ElevenFiveC40SingletonExclusion.lean",
    "Erdos506/V1/ElevenFiveC40SmallFinish.lean",
    "Erdos506/V1/ElevenFiveC40SmallFiveFinish.lean",
    "Erdos506/V1/ElevenFiveC40SmallFiveGeometryFinish.lean",
    "Erdos506/V1/ElevenFiveC40SmallProfileFinish.lean",
    "Erdos506/V1/ElevenFiveC40SmallSixFinish.lean",
    "Erdos506/V1/ElevenFiveC40SmallSixPageCapFinish.lean",
    "Erdos506/V1/ElevenFiveC40TwoBaseCapacity.lean",
    "Erdos506/V1/ElevenFiveCircleTraceComparison.lean",
    "Erdos506/V1/ElevenFiveFourStarHarmonic.lean",
    "Erdos506/V1/ElevenFiveFourStarHarmonicCompletion.lean",
    "Erdos506/V1/ElevenFiveFourStarNormalTrace.lean",
    "Erdos506/V1/ElevenFiveFourStarRealization.lean",
    "Erdos506/V1/ElevenFiveGeometryFinal.lean",
    "Erdos506/V1/ElevenFiveHarmonicFiveCap.lean",
    "Erdos506/V1/ElevenFiveHostOverload.lean",
    "Erdos506/V1/ElevenFiveInversionLineParameter.lean",
    "Erdos506/V1/ElevenFiveK3DisjointFourLines.lean",
    "Erdos506/V1/ElevenFiveLineHarmonicCap.lean",
    "Erdos506/V1/ElevenFiveLineTraceComparison.lean",
    "Erdos506/V1/ElevenGammaSix.lean",
    "Erdos506/V1/ElevenGammaSixConfiguration.lean",
    "Erdos506/V1/ElevenGammaSixFront.lean",
    "Erdos506/V1/ElevenGammaSixLocalizedEvenCore.lean",
    "Erdos506/V1/ElevenGammaSixLowOrdinary.lean",
    "Erdos506/V1/ElevenTwelveOuter.lean",
    "Erdos506/V1/FiniteCaps.lean",
    "Erdos506/V1/FiniteConstructionCertificate.lean",
    "Erdos506/V1/FiniteHardCore.lean",
    "Erdos506/V1/FiniteRange.lean",
    "Erdos506/V1/Fourteen.lean",
    "Erdos506/V1/FourteenResidual.lean",
    "Erdos506/V1/FourteenSelected.lean",
    "Erdos506/V1/HalfCap.lean",
    "Erdos506/V1/InversionAugmentation.lean",
    "Erdos506/V1/LangerApplicationAssembly.lean",
    "Erdos506/V1/LangerApplicationEighteenEightCircleFinish.lean",
    "Erdos506/V1/LangerApplicationFifteenLineSevenFinish.lean",
    "Erdos506/V1/LangerApplicationFifteenLineSixFinish.lean",
    "Erdos506/V1/LangerApplicationFifteenSevenCircleFinish.lean",
    "Erdos506/V1/LangerApplicationFifteenSevenCircleResidual.lean",
    "Erdos506/V1/LangerApplicationFifteenSixCircleFinish.lean",
    "Erdos506/V1/LangerApplicationFiniteWindow.lean",
    "Erdos506/V1/LangerApplicationFiniteWindowFinal.lean",
    "Erdos506/V1/LangerApplicationFourteenSixCircleFinish.lean",
    "Erdos506/V1/LangerApplicationFourteenSixCircleFunctional.lean",
    "Erdos506/V1/LangerApplicationFourteenSixLineEndpoint.lean",
    "Erdos506/V1/LangerApplicationFourteenSixLineFinish.lean",
    "Erdos506/V1/LangerApplicationFourteenSixResidual.lean",
    "Erdos506/V1/LangerApplicationLineSixResidual.lean",
    "Erdos506/V1/LangerApplicationOutsiderCirclePencilFinish.lean",
    "Erdos506/V1/LangerApplicationRichBlockResidual.lean",
    "Erdos506/V1/LangerApplicationRichCircleEasyFinish.lean",
    "Erdos506/V1/LangerApplicationRichCircleTailFinish.lean",
    "Erdos506/V1/LangerApplicationSeventeenEightCircleFinish.lean",
    "Erdos506/V1/LangerApplicationSixteenEightCircleSplit.lean",
    "Erdos506/V1/LangerApplicationSixteenSevenCircleFinish.lean",
    "Erdos506/V1/LangerApplicationTail.lean",
    "Erdos506/V1/LangerGrouping.lean",
    "Erdos506/V1/LangerRow.lean",
    "Erdos506/V1/LargeMaster.lean",
    "Erdos506/V1/Main.lean",
    "Erdos506/V1/Model.lean",
    "Erdos506/V1/Nine.lean",
    "Erdos506/V1/NineComplete.lean",
    "Erdos506/V1/NineFive.lean",
    "Erdos506/V1/NineFiveArithmetic.lean",
    "Erdos506/V1/NineFiveConcyclic.lean",
    "Erdos506/V1/NineOrdinaryMatchingCap.lean",
    "Erdos506/V1/PairedConstruction.lean",
    "Erdos506/V1/PivotGeometry.lean",
    "Erdos506/V1/PivotMelchiorSlack.lean",
    "Erdos506/V1/PivotThreeLines.lean",
    "Erdos506/V1/RestoredPivot.lean",
    "Erdos506/V1/RichBlockPencil.lean",
    "Erdos506/V1/Seven.lean",
    "Erdos506/V1/SharpEightConstruction.lean",
    "Erdos506/V1/SharpSevenConstruction.lean",
    "Erdos506/V1/SharpSixConstruction.lean",
    "Erdos506/V1/Sharpness.lean",
    "Erdos506/V1/SmallBasic.lean",
    "Erdos506/V1/SmallReduction.lean",
    "Erdos506/V1/SmallSix.lean",
    "Erdos506/V1/SmallSixClassifier.lean",
    "Erdos506/V1/Ten.lean",
    "Erdos506/V1/TenFive.lean",
    "Erdos506/V1/TenFiveFourPentagon.lean",
    "Erdos506/V1/TenFiveGeometry.lean",
    "Erdos506/V1/TenFivePunctured.lean",
    "Erdos506/V1/TenFiveRows.lean",
    "Erdos506/V1/TenFiveScalar.lean",
    "Erdos506/V1/TenFiveSixPower.lean",
    "Erdos506/V1/TenFiveThreePentagon.lean",
    "Erdos506/V1/TenFiveThreePentagonArithmetic.lean",
    "Erdos506/V1/TenFiveThreePentagonFinite.lean",
    "Erdos506/V1/TenFiveTwoPentagonCrossBlocks.lean",
    "Erdos506/V1/TenFiveTwoPentagonFactorization.lean",
    "Erdos506/V1/TenFiveTwoPentagonGolden.lean",
    "Erdos506/V1/TenFiveTwoPentagonGoldenAxis.lean",
    "Erdos506/V1/TenFiveTwoPentagonGoldenConcurrency.lean",
    "Erdos506/V1/TenFiveTwoPentagonGoldenLabelling.lean",
    "Erdos506/V1/TenFiveTwoPentagonGoldenMatching.lean",
    "Erdos506/V1/TenFiveTwoPentagonMeeting.lean",
    "Erdos506/V1/TenFiveTwoPentagonRows.lean",
    "Erdos506/V1/TenFiveTwoPentagonSaturation.lean",
    "Erdos506/V1/TenFour.lean",
    "Erdos506/V1/TenGammaSix.lean",
    "Erdos506/V1/TenLocalParity.lean",
    "Erdos506/V1/TenLocalTable.lean",
    "Erdos506/V1/TenTwoPentagonCrossBlockPivot.lean",
    "Erdos506/V1/Thirteen.lean",
    "Erdos506/V1/ThirteenFive.lean",
    "Erdos506/V1/ThirteenFull.lean",
    "Erdos506/V1/ThirteenSix.lean",
    "Erdos506/V1/ThirteenSixConservationA.lean",
    "Erdos506/V1/ThirteenSixConservationB.lean",
    "Erdos506/V1/ThirteenSixCore.lean",
    "Erdos506/V1/ThirteenSixFull.lean",
    "Erdos506/V1/ThirteenSixOpening.lean",
    "Erdos506/V1/ThirteenSixTerminal.lean",
    "Erdos506/V1/Twelve.lean",
    "Erdos506/V1/TwelveDirectionDefectDerivation.lean",
    "Erdos506/V1/TwelveDirectionFinish.lean",
    "Erdos506/V1/TwelveDirectionOffStarGeometry.lean",
    "Erdos506/V1/TwelveDirectionProjectiveChartBridge.lean",
    "Erdos506/V1/TwelveDirectionProof.lean",
    "Erdos506/V1/TwelveFive.lean",
    "Erdos506/V1/TwelveGalleryDerivation.lean",
    "Erdos506/V1/TwelveGalleryProof.lean",
    "Erdos506/V1/TwelveGalleryTypeACensusFinish.lean",
    "Erdos506/V1/TwelveGalleryTypeACutSaturationFinish.lean",
    "Erdos506/V1/TwelveGalleryTypeATriangulationFinish.lean",
    "Erdos506/V1/TwelveGalleryTypeBFinish.lean",
    "Erdos506/V1/TwelveGammaFiveFront.lean",
    "Erdos506/V1/TwelveGeometry.lean",
    "Erdos506/V1/TwelveGram.lean",
    "Erdos506/V1/TwelveGridEntrance.lean",
    "Erdos506/V1/TwelveGridGeometryFinal.lean",
    "Erdos506/V1/TwelveGridIncidenceExtraction.lean",
    "Erdos506/V1/TwelveGridIncidenceExtractionMoments.lean",
    "Erdos506/V1/TwelveGridJOneCap.lean",
    "Erdos506/V1/TwelveGridJOneParametricBridge.lean",
    "Erdos506/V1/TwelveGridNormalTransfer.lean",
    "Erdos506/V1/TwelveGridParametricEndpoint.lean",
    "Erdos506/V1/TwelveGridParametricObstruction.lean",
    "Erdos506/V1/TwelveGridProjectiveNormalization.lean",
    "Erdos506/V1/TwelveGridReconstructionBridge.lean",
    "Erdos506/V1/TwelveGridTransversalExtraction.lean",
    "Erdos506/V1/TwelveSix.lean",
    "Erdos506/V1/TwelveSixCore.lean",
    "Erdos506/V1/TwelveSixLower.lean",
    "Erdos506/V1/TwelveSixLowerOneBlock.lean",
    "Erdos506/V1/TwelveSixLowerTwoBlocks.lean",
    "Erdos506/V1/TwelveSixRows.lean",
    "Erdos506/V1/TwelveSixSpine.lean",
    "Erdos506/V1/TwelveSixSpineData.lean",
    "Erdos506/V1/TwelveSixUpper.lean",
    "Erdos506/V1/UniversalRows.lean",
    "Erdos506/V3/Arithmetic.lean",
    "Erdos506/V3/Census.lean",
    "Erdos506/V3/CircleInversion.lean",
    "Erdos506/V3/Construction.lean",
    "Erdos506/V3/DirectedPower.lean",
    "Erdos506/V3/EquationCircle.lean",
    "Erdos506/V3/ExceptionalEight.lean",
    "Erdos506/V3/ExceptionalEightMain.lean",
    "Erdos506/V3/FanoPattern.lean",
    "Erdos506/V3/FanoStrict.lean",
    "Erdos506/V3/FiveCircle.lean",
    "Erdos506/V3/FiveCircleDesign.lean",
    "Erdos506/V3/FiveCircleStrict.lean",
    "Erdos506/V3/Functional.lean",
    "Erdos506/V3/InversionLine.lean",
    "Erdos506/V3/Main.lean",
    "Erdos506/V3/MenelausPower.lean",
    "Erdos506/V3/Model.lean",
    "Erdos506/V3/NearCircle.lean",
    "Erdos506/V3/PivotGeometry.lean",
    "Erdos506/V3/PivotSum.lean",
    "Erdos506/V3/RichCircle.lean",
    "Erdos506/V3/Routing.lean",
    "Erdos506/V3/RoutingArithmetic.lean",
    "Erdos506/V3/SixFivePattern.lean",
    "Erdos506/V3/SixFivePower.lean",
    "Erdos506/V3/SmallCases.lean",
    "Erdos506/V3/SmallPacking.lean",
    "Erdos506/V3/SmallRouting.lean",
    "Erdos506/V3/TrianglePower.lean",
    "Erdos506/V4/Arithmetic.lean",
    "Erdos506/V4/CircleBridge.lean",
    "Erdos506/V4/Main.lean",
    "Erdos506/V4/Model.lean",
    "Erdos506/V4/RichestLine.lean",
]
BASE = {
    "mathlib",
    "batteries",
    "plausible",
    "LeanSearchClient",
    "importGraph",
    "proofwidgets",
    "aesop",
    "Qq",
    "Cli",
}


def read_archive(path: Path) -> dict[str, bytes]:
    files = {}
    seen = set()
    with tarfile.open(path) as tree:
        if tree.pax_headers.get("comment") != COMMIT:
            raise SystemExit("Wrong archive commit")
        for entry in tree:
            name = entry.name
            p = Path(name)
            if (
                name.casefold() in seen
                or p.is_absolute()
                or str(p) != name
                or not re.fullmatch(r"[a-zA-Z0-9_./-]+", name)
                or {".git", ".lake", ".."} & set(p.parts)
            ):
                raise SystemExit(f"Unsafe path {name}")
            seen.add(name.casefold())
            if entry.isdir():
                continue
            if not entry.isfile() or entry.mode & 0o7111:
                raise SystemExit(f"Unexpected file {name}")
            files[name] = tree.extractfile(entry).read()
    if len(files) != 452:
        raise SystemExit("Wrong archive size")
    return files


def compare(work: Path, files: dict) -> None:
    upstream = work / "upstream"
    subprocess.run(
        ["git", "init", "-q", "--bare", "--template=", str(upstream)], check=True
    )
    try:
        git(
            upstream,
            "fetch",
            "-q",
            "--depth=1",
            "--no-tags",
            "--no-recurse-submodules",
            f"https://github.com/{REPO}.git",
            COMMIT,
        )
        if git(upstream, "rev-parse", "FETCH_HEAD") != COMMIT:
            raise RuntimeError("Wrong commit")
        fresh = work / "fresh.tar"
        git(upstream, "archive", "--format=tar", "-o", str(fresh), COMMIT, "--", *PATHS)
        if read_archive(fresh) != files:
            raise RuntimeError("File contents differ")
    except (SystemExit, OSError, tarfile.TarError, RuntimeError) as error:
        print(f"WARNING: fresh comparison of {COMMIT} failed: {error}", file=sys.stderr)
    else:
        print(f"Held files match git archive {COMMIT}")


def entries(folder: Path, project: Path):
    """Enumerate source paths including directories, excluding Lake's output."""
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == project / ".lake":
                continue
            yield from entries(path, project)
        elif not stat.S_ISREG(mode):
            raise SystemExit(f"Unexpected source file type: {path}")
        yield path, mode


def git(path: Path, *args: str) -> str:
    """Run a fixed Git command against the scratch repository."""
    cmd = ["git", "--no-optional-locks", "-C", str(path), *args]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(
            f"{cmd} failed (exit {result.returncode}): {result.stderr!r}"
        )
    return result.stdout.strip()


def package(path: Path, pin: dict, fetch: bool = False) -> None:
    url, rev = pin["url"], pin["rev"]
    if fetch:
        subprocess.run(["git", "init", "-q", "--template=", str(path)], check=True)
        git(path, "remote", "add", "origin", url)
        git(
            path,
            "fetch",
            "-q",
            "--no-tags",
            "--depth=1",
            "--no-recurse-submodules",
            "origin",
            rev,
        )
        git(path, "checkout", "-q", "--detach", "FETCH_HEAD")
    if (
        path.is_symlink()
        or not (path / ".git").is_dir()
        or git(path, "rev-parse", "HEAD") != rev
        or git(path, "remote", "get-url", "origin") != url
        or git(path, "status", "--porcelain", "--untracked-files=no")
    ):
        raise SystemExit(f"Changed dependency {path}")


def packages(folder: Path, pins: list[dict], fetch: bool = False) -> None:
    if fetch:
        folder.mkdir(parents=True)
    for pin in pins:
        package(folder / pin["name"], pin, fetch)
    if (
        folder.is_symlink()
        or len({p["name"] for p in pins}) != len(pins)
        or {path.name for path in folder.iterdir()} != {p["name"] for p in pins}
    ):
        raise SystemExit(f"Unexpected dependency set {folder}")


def no_build(project: Path) -> None:
    build = project / ".lake/build"
    if build.is_symlink() or (build.exists() and any(build.iterdir())):
        raise SystemExit(f"Outputs before build {project}")


def compare_tree(root: Path, project: Path, expected: dict[str, bytes]) -> None:
    """Allow only tracked files plus the specified scratch additions, outside .lake."""
    files = {}
    if root.is_symlink() or not root.is_dir():
        raise SystemExit(f"Invalid project root {root}")
    for path, mode in entries(root, project):
        if stat.S_ISREG(mode):
            if mode & 0o7111 or path.stat().st_nlink != 1:
                raise SystemExit(f"Unexpected mode or hard link {path}")
            files[str(path.relative_to(root))] = path.read_bytes()
    if files != expected:
        raise SystemExit(f"Changed source or configuration in {project}")


def check_reader(lines: list[str], target: str, solution: str) -> None:
    """Use the same strict checks on the guest record and the host's log."""
    preflight = solution == "Init.Core"
    if len(lines) != 9 or [line.split()[0] for line in lines if line] != [
        "lean_version:",
        "imported",
        "closure",
        "unsafe",
        "axioms",
        "kernel",
        "challenge",
        "statement",
        "RESULT:",
    ]:
        raise SystemExit(f"Unexpected reader output: {lines}")

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f"Invalid replay record for {prefix!r}: {matches}")
        return match

    name = re.escape(target)
    record("lean_version:", rf"lean_version: 4\.30\.0 \({LEAN}\)")
    record(
        "imported ",
        rf"imported {re.escape(solution)} with [1-9][0-9]* constants in [0-9]+ ms",
    )
    closure = record(
        "closure of ", rf"closure of {name}: ([1-9][0-9]*) constants \[(.*)\]"
    )
    parts = re.findall(
        r"\((axiom|def|theorem|opaque|quot|inductive|ctor|rec), ([1-9][0-9]*)\)",
        closure.group(2),
    )
    counts = {kind: int(n) for kind, n in parts}
    if (
        len(parts) != len(counts)
        or sum(counts.values()) != int(closure.group(1))
        or counts.get("axiom", 0) != (0 if preflight else len(AXIOMS))
        or not counts.get("theorem")
        or ", ".join(f"({kind}, {n})" for kind, n in parts) != closure.group(2)
    ):
        raise SystemExit("Inconsistent closure counts")
    record(
        "unsafe or partial constants",
        r"unsafe or partial constants in closure \(not replayed by Environment.replay\): \[\]",
    )
    names = record("axioms in closure:", r"axioms in closure: #\[(.*)\]").group(1)
    expected = [] if preflight else AXIOMS
    if sorted(names.split(", ") if names else []) != sorted(expected):
        raise SystemExit(f"Unexpected axioms in closure: {names}")
    record(
        "kernel replay into",
        r"kernel replay into an empty environment: OK in [0-9]+ ms",
    )
    record("challenge ", rf"challenge {name} type == solution {name} type: true")
    record(
        "statement closure:",
        r"statement closure: [1-9][0-9]* constants, "
        r"identical in challenge and solution: true #\[\]",
    )
    record("RESULT:", "RESULT: PASS")


def check_comparator(
    log: list[str], calls: list[str], solution: str, targets: list[str]
) -> None:
    """Check the complete exported set and the four strict Landlock invocations."""
    primitives = [
        "Nat.add",
        "Nat.sub",
        "Nat.mul",
        "Nat.pow",
        "Nat.gcd",
        "Nat.div",
        "Nat.mod",
        "Nat.beq",
        "Nat.ble",
        "Nat.land",
        "Nat.lor",
        "Nat.xor",
        "Nat.shiftLeft",
        "Nat.shiftRight",
        "String.ofList",
    ]
    names = ", ".join([*targets, *AXIOMS, *primitives])
    required = [
        "Building Challenge",
        f"Exporting #[{names}] from Challenge",
        f"Building {solution}",
        f"Exporting #[{names}] from {solution}",
        "Running Lean default kernel on solution.",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ]
    prefixes = (
        "Building ",
        "Exporting ",
        "Running Lean default kernel",
        "Lean default kernel ",
        "Your solution ",
        "Running nanoda",
    )
    actual = [line for line in log if line.startswith(prefixes)]
    if actual != required:
        raise SystemExit(f"Unexpected Comparator sequence: {actual}")
    jobs = [
        i
        for i, line in enumerate(log)
        if re.fullmatch(r"Build completed successfully \([1-9][0-9]* jobs\)\.", line)
    ]
    if len(jobs) != 2 or not all(
        log.index(required[2 * i]) < job < log.index(required[2 * i + 1])
        for i, job in enumerate(jobs)
    ):
        raise SystemExit("Expected two successful builds before their exports")
    guard = "Stand-in" if sys.platform == "darwin" else "Strict landrun"
    if calls != [
        f"{guard} {command} {module}"
        for module in ("Challenge", solution)
        for command in ("lake", "lean4export")
    ]:
        raise SystemExit(f"Unexpected landrun calls: {calls}")


def check_print(lines: list[str], target: str) -> None:
    printed = "\n".join(lines)
    match = re.fullmatch(
        rf"'{re.escape(target)}' depends on axioms: \[([^\]]+)\]", printed
    )
    if not match or sorted(re.split(r",\s+", match.group(1))) != sorted(AXIOMS):
        raise SystemExit(f"Wrong printed axioms for {target}: {printed}")


def verify_tools(work: Path, phase: str) -> None:
    fetch = phase == "fetch"
    for name, pin in VERIFIERS.items():
        path = work / "tools" / name
        package(path, pin, fetch)
        lock = json.loads((path / "lake-manifest.json").read_bytes())
        if (
            lock["packages"] != pin["packages"]
            or (path / "lean-toolchain").read_text().strip()
            != "leanprover/lean4:v4.30.0"
        ):
            raise SystemExit("Verifier lock or toolchain mismatch")
        if pin["packages"] or (path / ".lake/packages").exists():
            packages(path / ".lake/packages", pin["packages"], fetch)
        if phase in ("fetch", "fetched", "ready"):
            no_build(path)
            for dependency in pin["packages"]:
                no_build(path / ".lake/packages" / dependency["name"])


def verify(work: Path, phase: str) -> None:
    files = read_archive(ARCHIVE)
    src = work / "src"
    project = src / ROOT
    lock = json.loads(files[str(ROOT / "lake-manifest.json")])
    if lock["packages"] != PINS or lock["packagesDir"] != ".lake/packages":
        raise SystemExit("Changed manifest")
    if (
        files[str(ROOT / "lean-toolchain")].decode().strip()
        != "leanprover/lean4:v4.30.0"
    ):
        raise SystemExit("Unexpected toolchain")
    if files["LICENSE"] != (CONFIG / "LICENSE").read_bytes():
        raise SystemExit("License mismatch")
    expected = {
        "challenge_module": "Challenge",
        "solution_module": SOLUTION,
        "theorem_names": TARGETS,
        "definition_names": [],
        "permitted_axioms": AXIOMS,
        "enable_nanoda": False,
    }
    if json.loads((CONFIG / "comparator.json").read_bytes()) != expected:
        raise SystemExit("Unexpected comparison")
    if phase == "fetch":
        src.mkdir()
        for name, data in files.items():
            path = src / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                out.write(data)
        compare_tree(src, project, files)
        compare(work, files)
    verify_tools(work, phase)
    base = work / "cache"
    checkout = project / ".lake/packages"
    shared = [pin for pin in PINS if pin["name"] in BASE]
    if len(shared) != 9:
        raise SystemExit("Unexpected Mathlib package set")
    if phase == "fetch":
        # Keep all proof modules and executable project configuration away
        # from the networked cache invocation.
        base.mkdir()
        mathlib = next(pin for pin in shared if pin["name"] == "mathlib")
        (base / "lean-toolchain").write_bytes(files[str(ROOT / "lean-toolchain")])
        (base / "lakefile.toml").write_text(
            f'name = "cache_input"\n\n[[require]]\nname = "mathlib"\n'
            f'git = "{mathlib["url"]}"\nrev = "{mathlib["inputRev"]}"\n'
        )
        (base / "lake-manifest.json").write_text(
            json.dumps(dict(lock, packages=shared, name="cache_input")) + "\n"
        )
        packages(base / ".lake/packages", shared, True)
        extras = [pin for pin in PINS if pin["name"] not in BASE]
        packages(work / "extra", extras, True)
        return
    if phase == "fetched":
        packages(base / ".lake/packages", shared)
        checkout.parent.mkdir()
        (base / ".lake/packages").rename(checkout)
        for pin in PINS:
            if pin["name"] not in BASE:
                (work / "extra" / pin["name"]).rename(checkout / pin["name"])
        compare_tree(src, project, files)
        with (project / LAKE).open("ab") as out:
            out.write(ADD)
        for name in ("Challenge.lean", "comparator.json"):
            with (project / name).open("xb") as out:
                out.write((CONFIG / name).read_bytes())
    files[str(ROOT / LAKE)] += ADD
    for name in ("Challenge.lean", "comparator.json"):
        files[str(ROOT / name)] = (CONFIG / name).read_bytes()
    compare_tree(src, project, files)
    packages(checkout, PINS)
    if not (checkout / "mathlib/.lake/build/lib/lean/Mathlib.olean").is_file():
        raise SystemExit("Mathlib cache missing")
    if phase in ("fetched", "ready", "before"):
        no_build(project)
        for pin in PINS:
            if pin["name"] not in BASE:
                no_build(checkout / pin["name"])
    if phase in ("before", "comparator", "after"):
        check_reader(
            (work / "preflight.log").read_text().splitlines(),
            "Nat.add_zero",
            "Init.Core",
        )
    if phase in ("comparator", "after"):
        lean = project / ".lake/build/lib/lean"
        outputs = {str(p.relative_to(lean)) for p in lean.rglob("*.olean")}
        if outputs != {str(Path(name).with_suffix(".olean")) for name in MODULES} | {
            "Challenge.olean"
        }:
            raise SystemExit("Unexpected project module set")
        check_comparator(
            (work / "comparator.log").read_text().splitlines(),
            (work / "landrun.log").read_text().splitlines(),
            SOLUTION,
            TARGETS,
        )
    if phase == "after":
        for target in TARGETS:
            check_reader(
                (work / f"{target}.replay.log").read_text().splitlines(),
                target,
                SOLUTION,
            )
            check_print(
                (work / f"{target}.axioms.log").read_text().splitlines(), target
            )


if __name__ == "__main__":
    stage, folder = sys.argv[1:]
    if stage not in ("fetch", "fetched", "ready", "before", "comparator", "after"):
        raise SystemExit("Unexpected stage")
    verify(Path(folder), stage)
